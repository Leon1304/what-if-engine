// Lieferschacht bei großen Mengen (Leon 02.12.2026: „Achte darauf, dass auch wirklich 60× aus dem Schacht kommt. Manchmal bleiben Waffen an der Klappe hängen.“)
// Zählt bestellte gegen angekommene Ware (app.items.map: frei / auf dem Band / im Automaten / im Fach …) und prüft, dass nichts in Klappe oder Schacht hängt:
//   F  Koop (zuerst, frisches Spiel): Gast sieht Schacht/Klappe, bekommt jede Einheit
//   A  60× Munition als Sammellieferung, Hebel am Pult von Hand
//   B  30 gemischte Waffen (lange Gewehre) als Sammellieferung + 3 × 10 Waffen normal
//   C  Speichern/Laden mitten in der Ausgabe
//   D  Abladefläche voll → Rest wartet im Schacht (HUD), nach dem Wegräumen geht es weiter
//   E  mit Förderband + Sortierer: 60× Munition + 20 Waffen
//   G  Großlieferung per Lieferwagen: 60× Munition + 30 Waffen auf Paletten
//   node crate/tools/chute-test.mjs [ausgabeordner]   → endet mit CHUTE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-chute'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html?net=local`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
async function open(tag) {
  const page = await ctx.newPage();
  page.on('pageerror', e => { fails++; console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log(`  [${tag}] console: ` + m.text()); } });
  await page.goto(URL0);
  await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  return page;
}
const page = await open('host');
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const until = async (cond, sec, arg) => { try { await page.waitForFunction(cond, arg, { timeout: sec * 1000, polling: 100 }); return true; } catch { return false; } };
const snap = async (n, eye, at) => {
  if (eye) await E(([e, a]) => { __cc.pause(true); const c = __cc.camera; c.position.set(...e); c.lookAt(...a); c.updateMatrixWorld(true); }, [eye, at]);
  await W(300); const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('  📷 ' + p);
  if (eye) await E(() => __cc.pause(false));
};

await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e7; A.eco.S.xp = 1e6;
  A.player.spawn(new A.camera.position.constructor(-6, 0, 4), 0);
  window.__ev = {}; A.listeners.push(n => { __ev[n] = (__ev[n] || 0) + 1; });
  // Bestellung sofort ankommen lassen; mode 'chute' = Sammellieferung, 'normal' = unter der Großliefer-Grenze bleiben (Teil-Bestellungen)
  window.__order = (cart, mode) => { const S = A.eco.S; if (mode === 'chute') S.bigNext = 'chute'; const r = A.order(cart); S.orders.forEach(o => o.at = S.time); return r.ok; };
  // Messung im Browser (jedes Bild): Verweildauer jeder Ware im Mündungsbereich, Klappenstand beim ersten Fall, höchstens gleichzeitig fallende Teile
  window.__mon = { dwell: {}, maxDwell: 0, flapAtDrop: 1, maxAir: 0, shaft: 0 };
  let last = A.time;
  const tick = () => {
    const S = A.stations, F = S._chuteFrame?.(), dt = A.time - last; last = A.time;
    if (F) {
      for (const it of A.items.map.values()) {
        if (it.state !== 'free') { delete __mon.dwell[it.id]; continue; }
        const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p), d = c.sub(F.drop.p);
        const inM = Math.abs(d.dot(F.ax)) < .91 && Math.abs(d.dot(F.az)) < .69 && d.y > -.7;
        if (inM && d.y > .05) __mon.shaft++;
        if (inM) { __mon.dwell[it.id] = (__mon.dwell[it.id] || 0) + dt; __mon.maxDwell = Math.max(__mon.maxDwell, __mon.dwell[it.id]); } else delete __mon.dwell[it.id];
      }
      const n = S.chuteAir?.length || 0; if (n > (__mon.air0 || 0)) __mon.flapAtDrop = Math.min(__mon.flapAtDrop, S.flap); __mon.air0 = n; __mon.maxAir = Math.max(__mon.maxAir, n);
    }
    requestAnimationFrame(tick);
  };
  tick();
  document.getElementById('ui').style.visibility = 'hidden';
});
await W(600);
const CH = await E(async () => { const m = await import('./js/stations.js'); window.__CHUTE = m.CHUTE; return { ...m.CHUTE }; });
const info = await E(() => { const F = __cc.stations._chuteFrame(); return { drop: F.drop.p.toArray().map(v => +v.toFixed(2)), open: F.open, reach: +F.reach.toFixed(3), col: !!F.col, colOn: F.col?.isEnabled() }; });
ok(info.col && info.colOn && info.open > 1.3, 'Schacht: Klappen-Kollision gefunden und zu, Klappe öffnet ' + JSON.stringify(info));

// Zählung: neue Ware (Ids nach dem Merkpunkt) je Schlüssel und Zustand; Schacht-Rest
const mark = () => E(() => { window.__id0 = __cc.items.nextId; window.__gone = {}; });
const tally = () => E(() => {
  const by = {}, st = {}; let n = 0;
  for (const it of __cc.items.map.values()) if (it.id >= __id0 && it.state !== 'gone') { by[it.key] = (by[it.key] || 0) + 1; st[it.state] = (st[it.state] || 0) + 1; n++; }
  for (const [k, v] of Object.entries(__gone)) { by[k] = (by[k] || 0) + v; n += v; st.cleared = (st.cleared || 0) + v; }
  return { n, by, st, q: __cc.stations.chuteQueue.length };
});
const same = (a, b) => Object.keys({ ...a, ...b }).every(k => (a[k] || 0) === (b[k] || 0));
// nach dem Fall: nichts in Mündung/Schacht, alles auf der Abladefläche (unter Haufenhöhe), nichts unter dem Boden, Klappe zu + Kollision an
const settled = () => E(() => {
  const S = __cc.stations, F = S._chuteFrame(), pad = __cc.world.spots.spot_pad; let hang = 0, high = 0, under = 0, far = 0, awake = 0;
  for (const it of __cc.items.map.values()) {
    if (it.id < __id0 || it.state !== 'free') continue;
    const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p), d = c.clone().sub(F.drop.p);
    if (Math.abs(d.dot(F.ax)) < .91 && Math.abs(d.dot(F.az)) < .69 && d.y > -.7) hang++;
    if (c.y > 1.7) high++; if (c.y < -.05) under++; if (Math.hypot(c.x - pad.p.x, c.z - pad.p.z) > 4) far++;
    if (!it.body.isSleeping() && Math.hypot(...['x', 'y', 'z'].map(k => it.body.linvel()[k])) > .2) awake++;
  }
  return { hang, high, under, far, awake, flap: +S.flap.toFixed(2), col: S._chuteFrame().col.isEnabled(), q: S.chuteQueue.length, dropping: S.dropping };
});
const resetMon = () => E(() => { Object.assign(__mon, { dwell: {}, maxDwell: 0, flapAtDrop: 1, maxAir: 0, shaft: 0 }); window.__ev.itemRescued = 0; });
const mon = () => E(() => ({ maxDwell: +__mon.maxDwell.toFixed(2), flapAtDrop: +__mon.flapAtDrop.toFixed(3), maxAir: __mon.maxAir, shaft: __mon.shaft, rescued: __ev.itemRescued || 0 }));
// Abladefläche leer räumen (wie ein Spieler, der wegträgt): zählt als angekommen
const clearPad = () => E(() => { for (const it of [...__cc.items.map.values()]) if (it.id >= __id0 && it.state === 'free') { __gone[it.key] = (__gone[it.key] || 0) + 1; __cc.items.remove(it); } });
const waitDone = async (sec = 40) => { const a = await until(() => !__cc.stations.chuteQueue.length && !__cc.stations.dropping, sec); await until(() => !__cc.stations.mouthBusy && __cc.stations.flap < .03, 6); await W(1800); return a; };
const LONG = ['longshot', 'reaper', 'anvil', 'marksman', 'sabre', 'brute', 'coach', 'riot', 'kestrel', 'falcon'];
const D = await E(() => { const S = __cc.stations, P = __cc.world.markWorld(S.chute, 'm_drop').p; return [P.x, P.y, P.z]; });
const EYE = [D[0] + 3.6, 2.2, D[2] + 3.4], AT = [D[0], 1.2, D[2]];

// ---------- F: Koop (Gast) ----------
const host = page, guest = await open('gast');
await host.evaluate(() => { __cc.ui.openPause(); __cc.ui.setPage('coop'); document.querySelector('[data-do=open]').click(); });
await host.waitForFunction(() => __cc.coop.host, null, { timeout: 30000 });
const code = await host.evaluate(() => __cc.coop.code); await host.evaluate(() => { __cc.ui.play(); document.getElementById('ui').style.visibility = 'hidden'; });
await guest.evaluate(c => { __cc.settings.quality = 'low'; __cc.settings.intro = false; __cc.applySettings?.(); __cc.ui.setPage('coop'); document.getElementById('coName').value = 'Gast'; document.getElementById('coCode').value = c.toLowerCase(); document.querySelector('[data-do=join]').click(); }, code);
await guest.waitForFunction(() => __cc.coop.guest && __cc.ui.mode === 'play', null, { timeout: 30000 });
await W(1500);
await mark(); await resetMon();
const cartF = { 'a:a45': 30, 'w:marksman': 5, 'w:sabre': 5 };
await E(c => __order(c, 'chute'), cartF); await until(() => __cc.stations.chuteQueue.length === 40, 10);
ok(await guest.waitForFunction(() => __cc.stations.chuteQueue.length === 40, null, { timeout: 8000 }).then(() => true).catch(() => false), 'F: Gast sieht 40 im Schacht');
await E(() => __cc.stations.releaseChute());
const gf = await guest.waitForFunction(() => __cc.stations.flap > .9, null, { timeout: 8000 }).then(() => true).catch(() => false);
ok(gf, 'F: Klappe öffnet auch beim Gast ' + JSON.stringify(await guest.evaluate(() => ({ q: __cc.stations.chuteQueue.length, dr: __cc.stations.dropping, fw: __cc.stations.flapWant, flap: +__cc.stations.flap.toFixed(2), n: __cc.items.map.size, guest: __cc.coop.guest, role: __cc.coop.role }))));
ok(await waitDone(), 'F: Schacht leer (Host)');
await W(1500);
let t = await tally();
const gt = await guest.evaluate(id0 => { const by = {}; for (const it of __cc.items.map.values()) if (it.id >= id0 && it.state !== 'gone') by[it.key] = (by[it.key] || 0) + 1; return { by, q: __cc.stations.chuteQueue.length, flap: +__cc.stations.flap.toFixed(2) }; }, await E(() => __id0));
ok(t.n === 40 && same(t.by, cartF), 'F: Host 40 von 40 ' + JSON.stringify(t));
ok(same(gt.by, cartF) && gt.q === 0 && gt.flap < .05, 'F: Gast hat dieselbe Ware, Schacht leer, Klappe zu ' + JSON.stringify(gt));
await guest.close();

// ---------- A: 60× Munition, Sammellieferung, Hebel von Hand ----------
await mark(); await resetMon();
ok(await E(() => __order({ 'a:a9': 60 }, 'chute')), 'A: 60× 9 mm bestellt');
ok(await until(() => __cc.stations.chuteQueue.length === 60, 10), 'A: alle 60 im Schacht (Sammellieferung, kein Lieferwagen) ' + JSON.stringify(await E(() => ({ q: __cc.stations.chuteQueue.length, bulk: __cc.stations.chuteQueue.every(d => d.bulk), runs: __cc.bulk.runs.length }))));
const pl = await E(() => __cc.stations.pullLever()); ok(pl.ok, 'A: Hebel gezogen ' + JSON.stringify(pl));
await until(() => __cc.stations.dropping, 3); await W(1200); await snap('a1-munition-faellt', EYE, AT);
ok(await waitDone(), 'A: Schacht leer');
t = await tally(); let s = await settled(), m = await mon();
ok(t.n === 60 && same(t.by, { 'a:a9': 60 }) && t.q === 0, 'A: 60 von 60 angekommen ' + JSON.stringify(t));
ok(!s.hang && !s.under && !s.far && !s.high, 'A: nichts hängt in Klappe/Schacht, alles auf der Abladefläche ' + JSON.stringify(s));
ok(s.flap < .03 && s.col, 'A: Klappe danach zu, Kollision wieder an');
ok(m.flapAtDrop >= .95 && m.maxAir <= CH.air && m.maxDwell < .6 && !m.shaft, 'A: Klappe ganz offen vor dem ersten Teil, getaktet, keine Verweilzeit in der Mündung ' + JSON.stringify(m));
await snap('a2-munition-liegt', EYE, AT);
await clearPad();

// ---------- B: 30 gemischte Waffen (Sammellieferung) + 3 × 10 normal ----------
await mark(); await resetMon();
const cartB = {}; for (let i = 0; i < 30; i++) cartB['w:' + LONG[i % 10]] = (cartB['w:' + LONG[i % 10]] || 0) + 1;
ok(await E(c => __order(c, 'chute'), cartB), 'B1: 30 Waffen bestellt');
await until(() => __cc.stations.chuteQueue.length === 30, 10); await E(() => __cc.stations.releaseChute());
await W(1300); await snap('b1-waffen-fallen', EYE, AT); await snap('b1b-klappe-seite', [D[0] + .4, 2.3, D[2] - 3.6], [D[0] - .3, 2.5, D[2]]);
ok(await waitDone(), 'B1: Schacht leer');
t = await tally(); s = await settled(); m = await mon();
ok(t.n === 30 && same(t.by, cartB), 'B1: 30 von 30 Waffen angekommen ' + JSON.stringify(t));
ok(!s.hang && !s.under && !s.far && !s.high && s.col, 'B1: keine Waffe hängt an der Klappe ' + JSON.stringify(s));
ok(m.rescued === 0 && m.maxDwell < .6 && !m.shaft && m.flapAtDrop >= .95, 'B1: Wache musste nicht eingreifen ' + JSON.stringify(m));
await snap('b2-waffen-liegen', EYE, AT);
await clearPad(); await mark(); await resetMon();
const cartB2 = []; for (let k = 0; k < 3; k++) { const c = {}; for (let i = 0; i < 10; i++) c['w:' + LONG[(i + k * 3) % 10]] = (c['w:' + LONG[(i + k * 3) % 10]] || 0) + 1; cartB2.push(c); }
for (const c of cartB2) await E(c => __order(c, 'normal'), c);
ok(await until(() => __cc.stations.chuteQueue.length === 30 && !__cc.stations.chuteQueue.some(d => d.bulk), 10), 'B2: 3 × 10 Waffen normal im Schacht');
await E(() => __cc.stations.releaseChute());
ok(await waitDone(), 'B2: Schacht leer');
const wantB2 = {}; for (const c of cartB2) for (const [k, v] of Object.entries(c)) wantB2[k] = (wantB2[k] || 0) + v;
t = await tally(); s = await settled(); m = await mon();
ok(t.n === 30 && same(t.by, wantB2), 'B2: 30 von 30 angekommen ' + JSON.stringify(t));
ok(!s.hang && !s.under && !s.far && !s.high && m.rescued === 0 && m.maxDwell < .6 && !m.shaft, 'B2: nichts hängt ' + JSON.stringify({ ...s, ...m }));
await clearPad();

// ---------- C: Speichern/Laden mitten in der Ausgabe ----------
await mark(); await resetMon();
const cartC = { 'a:a556': 40, 'w:longshot': 6, 'w:anvil': 4 };
await E(c => __order(c, 'chute'), cartC); await until(() => __cc.stations.chuteQueue.length === 50, 10);
await E(() => __cc.stations.releaseChute()); await until(() => __cc.stations.chuteQueue.length < 35, 10);
const sv = await E(() => { const A = __cc, before = { q: A.stations.chuteQueue.length, air: A.stations.chuteAir.length }; A.save('8'); const okL = A.load('8'); A.ui.play(); A.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  return { okL, before, after: { q: A.stations.chuteQueue.length, dropping: A.stations.dropping } }; });
ok(sv.okL && sv.before.q > 0 && sv.after.q === sv.before.q && sv.after.dropping, 'C: Laden mitten in der Ausgabe, Rest läuft weiter ' + JSON.stringify(sv));
ok(await waitDone(), 'C: Schacht leer');
t = await tally(); s = await settled();
ok(t.n === 50 && same(t.by, cartC), 'C: 50 von 50 angekommen (nichts verloren, nichts doppelt) ' + JSON.stringify(t));
ok(!s.hang && !s.under && !s.far, 'C: nichts hängt ' + JSON.stringify(s));
await clearPad();

// ---------- D: Abladefläche voll → Rest wartet im Schacht ----------
await mark(); await resetMon();
await E(() => { const pad = __cc.world.spots.spot_pad, R = +(pad.ud?.r || 2.5) + .3; let n0 = 0; for (const it of __cc.items.map.values()) if (it.state === 'free' && Math.hypot(it.pose.p.x - pad.p.x, it.pose.p.z - pad.p.z) < R) n0++;
  __CHUTE.padMax0 = __CHUTE.padMax; __CHUTE.padMax = n0 + 25; });   // was schon auf der Fläche liegt, zählt mit
await E(() => __order({ 'a:a762': 45 }, 'chute')); await until(() => __cc.stations.chuteQueue.length === 45, 10);
await E(() => __cc.stations.releaseChute());
ok(await until(() => __cc.stations.padFull, 15), 'D: Abladefläche voll erkannt');
await W(2500);
const dw = await E(() => ({ q: __cc.stations.chuteQueue.length, full: __cc.stations.padFull, ev: __ev.padFull || 0, hud: document.querySelector('.h-side .sc.chute')?.textContent || '' }));
ok(dw.q > 0 && 45 - dw.q >= 25 && dw.full && dw.ev >= 1 && dw.hud.includes(String(dw.q)), 'D: Rest wartet im Schacht (mind. 25 gefallen; was über den Rand rollt, zählt nicht zur Fläche), HUD zeigt es ' + JSON.stringify(dw));
await E(() => { document.getElementById('ui').style.visibility = ''; }); await snap('d1-voll-hud'); await E(() => { document.getElementById('ui').style.visibility = 'hidden'; });
await clearPad();
ok(await waitDone(), 'D: nach dem Wegräumen geht es weiter, Schacht leer');
t = await tally(); s = await settled();
ok(t.n === 45 && same(t.by, { 'a:a762': 45 }), 'D: 45 von 45 angekommen ' + JSON.stringify(t));
ok(!s.hang && !s.under, 'D: nichts hängt ' + JSON.stringify(s));
await E(() => { __CHUTE.padMax = __CHUTE.padMax0; }); await clearPad();

// ---------- D2: Wache – Ware, die in der Mündung steckt, landet sanft auf der Abladefläche ----------
await mark(); await resetMon();
const rs = await E(async () => { const A = __cc, S = A.stations, F = S._chuteFrame(), V = A.camera.position.constructor, Q = A.camera.quaternion.constructor;
  const it = A.items.create('w:reaper'); S.lingerT = 3; S.flap = 1;   // Klappe offen (keine Kollision), Gewehr quer in den Schacht über die Mündung
  A.items.free(it, F.drop.p.clone().add(new V(0, .4, 0)), new Q().setFromAxisAngle(new V(0, 0, 1), 1.2), { sleep: true });
  const t0 = A.time; while (A.time - t0 < 4 && !(__ev.itemRescued > 0)) await new Promise(r => setTimeout(r, 50));
  await new Promise(r => setTimeout(r, 1500));
  const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p); return { rescued: __ev.itemRescued || 0, sec: +(A.time - t0).toFixed(2), y: +c.y.toFixed(2), state: it.state, r: +Math.hypot(c.x - F.drop.p.x, c.z - F.drop.p.z).toFixed(2) };
});
ok(rs.rescued === 1 && rs.state === 'free' && rs.y < .6 && rs.r > .8 && rs.r < 2.6, 'D2: steckende Waffe von der Wache auf die Abladefläche gesetzt ' + JSON.stringify(rs));
await clearPad();

// ---------- E: Förderband + Sortierer ----------
await mark(); await resetMon();
const bu = await E(() => { const r = ['z_racks', 'belt', 'sorter'].map(u => __cc.buyUpgrade(u)); __cc.automation.speed = 3; return r.every(x => x.ok) && !!__cc.automation.belt; });
ok(bu, 'E: Förderband + Sortierer gekauft');
await W(800);
const cartE = { 'a:a9': 60 }, cartE2 = {}; for (let i = 0; i < 20; i++) cartE2['w:' + LONG[i % 10]] = (cartE2['w:' + LONG[i % 10]] || 0) + 1;
await E(c => __order(c, 'chute'), cartE); await E(c => __order(c, 'normal'), cartE2);
ok(await until(() => __cc.automation.belt.falls.length || __cc.automation.belt.items.length, 15), 'E: Ware fällt aufs Band');
await W(1200); await snap('e1-band', [D[0] + 3.2, 2.6, D[2] + 2.6], [D[0] - .3, 1, D[2] - 1.5]);
ok(await until(() => !__cc.stations.chuteQueue.length && __cc.automation.idle(), 240), 'E: Schacht leer, Band/Sortierer fertig');
await W(1500);
const wantE = { ...cartE }; for (const [k, v] of Object.entries(cartE2)) wantE[k] = (wantE[k] || 0) + v;
t = await tally(); s = await settled(); m = await mon();
ok(t.n === 80 && same(t.by, wantE), 'E: 80 von 80 angekommen ' + JSON.stringify(t));
ok(!s.hang && !s.under && !m.shaft, 'E: nichts hängt ' + JSON.stringify({ ...s, ...m }));
ok(s.flap < .03 && s.col, 'E: Klappe danach zu');

// ---------- G: Großlieferung per Lieferwagen (Paletten im Hof): 60× Munition + 30 Waffen, jede Einheit kommt an ----------
await mark();
const cartG = { 'a:a9': 60 }; for (let i = 0; i < 30; i++) cartG['w:' + LONG[i % 10]] = (cartG['w:' + LONG[i % 10]] || 0) + 1;
await E(c => { __cc.eco.S.bigNext = 'truck'; return __order(c, 'truck'); }, cartG);
ok(await until(() => __cc.bulk.runs.length === 1, 10), 'G: Lieferwagen unterwegs');
await E(async () => { const A = __cc; A.timeScale = 3; while (A.bulk.runs.length && !A.bulk.runs[0].dropped) await new Promise(r => setTimeout(r, 100)); A.timeScale = 1; });
await W(2500);
t = await tally();
const pg = await E(() => __cc.vehicles?.pallets?.filter(P => P.del).length || 0);
ok(t.n === 90 && same(t.by, cartG) && t.q === 0, `G: 90 von 90 auf ${pg} Paletten ` + JSON.stringify(t));

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'CHUTE FAIL' : 'CHUTE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
