// Ausdauertest: alles gekauft, alle Mitarbeiter, Software-Regeln an → das Lager läuft lange im Zeitraffer.
// Prüft laufend: keine Seitenfehler, Warenbilanz („Atome“ = Teile + angebaute Mods + verpackte Ware + Schacht), keine NaN-/versunkenen Teile,
// Lkw kommen leer zurück, Aufträge werden bezahlt, Speichern/Laden mitten im Betrieb, Bildrate.
//   node crate/tools/play.mjs [ausgabeordner] [--min=20] [--scale=8]   → endet mit PLAY OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-play'); fs.mkdirSync(out, { recursive: true });
const arg = (n, d) => +((process.argv.find(a => a.startsWith('--' + n + '=')) || '').split('=')[1] || d);
const MIN = arg('min', 20), SCALE = arg('scale', 8);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const errs = [];
page.on('pageerror', e => { errs.push(e.message); console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); });
page.on('console', m => { if (/^(VOR|NACH) /.test(m.text())) console.log('  ' + m.text()); if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { errs.push(m.text()); console.log('  console error: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const shot = async n => { await page.screenshot({ path: path.join(out, n + '.png'), timeout: 120000 }); console.log('  📷 ' + path.join(out, n + '.png')); };   // Zeitlimit: unter Last (parallele Chromium-Läufe) warten Schriften länger

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(async () => { const D = await import('./js/data.js'); window.__NPW = Object.fromEntries(Object.keys(D.WEAPONS).map(w => [w, D.partsOf(w).length])); window.__buyable = k => !!D.kindOf(k).buyable; });
await E(() => {
  const A = __cc; A.newGame(); A.ui.play(); A.pause(false);
  A.eco.S.money = 3e6; A.eco.S.xp = 99999;
  // alle Ausbauten (mehrere Durchläufe wegen Voraussetzungen)
  for (let k = 0; k < 8; k++) for (const u of A.eco.upgradeList()) if (!u.owned) A.buyUpgrade(u.id);
  for (const s of A.eco.staff()) for (let i = s.n; i < s.max; i++) A.eco.hire(s.role);
  A.refresh();
  // Etiketten: gängige Ware je Fach
  const kinds = ['a:a9', 'a:a762', 'a:a556', 'a:a12', 'a:a45', 'k:kestrel', 'k:hornet', 'w:vexp9', 'w:duke45', 'w:brute', 'm:reddot', 'm:supp_r', 'm:comp', 'm:light', 'w:kestrel', 'w:falcon', 'm:vgrip', 'm:laser'];
  A.zones.slots().forEach((s, i) => { if (i < kinds.length) A.zones.labelSlot(s.id, kinds[i]); });
  A.eco.setRule('autoDispatch', { on: true, wait: 20 });
  A.eco.setRule('reorder', { 'k:kestrel': 4, 'w:vexp9': 4, 'a:a9': 6, 'a:a762': 4, 'm:reddot': 4, 'a:a12': 4, 'w:brute': 2, 'k:hornet': 2 });
  A.eco.setRule('accept', { on: true, minPay: 0, maxDist: 999, clients: [] });
  A.eco.setRule('insure', true);
  // Warenbilanz: Atome zählen, Zu-/Abgänge mitschreiben
  // Einzelteile zählen anteilig (ein Satz = ein Atom wie früher der Bausatz; __NPW aus data.partsOf, vorher gesetzt)
  const U = k => k.startsWith('e:') ? 0 : k.startsWith('p:') ? 1 / window.__NPW[k.slice(2).split('.')[0]] : 1;   // Leergut entsteht beim Bauen (kein Warenatom)
  window.__atoms = (onlyWorld = false) => { let n = 0;   // onlyWorld: Kisten auf fahrenden Lkw nicht zählen (werden nicht gespeichert)
    for (const it of A.items.map.values()) if (it.state !== 'gone') n += U(it.key) + (it.mods?.length || 0);
    for (const b of A.stations.benches) if (b.parts) n += b.parts.have.length / window.__NPW[b.parts.wid];
    for (const C of A.cases.all()) if (!(onlyWorld && C.truck != null)) for (const c of C.contents || []) n += 1 + (c.mods?.length || 0);
    for (const d of A.stations.chuteQueue) n += U(d.key) + (d.mods?.length || 0);
    for (const r of A.bulk?.runs || []) if (!r.dropped) for (const d of r.keys) n += U(d.key) + (d.mods?.length || 0);   // Großlieferung unterwegs (Lieferwagen)
    return Math.round(n * 1000) / 1000; };
  window.__bal = { in: 0, out: 0, start: __atoms(), paid: 0, robbed: 0 };
  const sq = A.stations.queueDelivery.bind(A.stations);
  A.stations.queueDelivery = o => { for (const l of o.lines) __bal.in += l.qty * (1 + (l.mods?.length || 0)); return sq(o); };
  const crm = A.cases.remove.bind(A.cases);
  A.cases.remove = C => { if (C.sealed || C.truck != null) for (const c of C.contents || []) __bal.out += 1 + (c.mods?.length || 0); return crm(C); };
  A.on((n, d) => { if (n === 'paid') __bal.paid++; if (n === 'tripEvent' && d?.kind === 'robbery') __bal.robbed++; });
  // wie ein Spieler: jede Spielminute den Bedarf offener Aufträge bestellen (Bausätze statt Komplettwaffen, Mods einzeln)
  window.__buyNeeds = () => {
    const stock = A.automation?._stockAll?.() || {}, cart = {};
    const add = (k, n) => { if (!__buyable(k)) return;   // Laborware ('d:') und Teile-/Zwischenprodukte gibt es nicht im Großhandel – stellt das Labor her (sonst lehnt order() den ganzen Korb ab)
      const have = stock[k] || 0, need = n - have; if (need > 0) { cart[k] = (cart[k] || 0) + need; stock[k] = have + need; } else stock[k] = have - n; };
    for (const c of A.eco.contracts()) {
      if (c.status !== 'open') continue;
      const C = A.cases.ofContract(c.id), inCase = C ? A.cases.itemsIn(C).map(it => ({ key: it.key, mods: it.mods })) : [];
      for (const r of A.eco.remaining(c.id, inCase)) {
        if (r.key.startsWith('w:') && A.eco.unlocked('k:' + r.key.slice(2))) add('k:' + r.key.slice(2), r.qty); else add(r.key, r.qty);
        for (const m of r.mods || []) add('m:' + m, r.qty);
      }
    }
    return Object.keys(cart).length ? A.order(cart) : null;
  };
  window.__diag = () => A.eco.contracts().map(c => { const C = A.cases.ofContract(c.id); const st = C ? A.cases.status(C) : null;
    return `#${c.id} ${c.status} st${c.station} fehlt:${st ? st.rem.map(r => r.qty + 'x' + r.key + (r.mods?.length ? '+' + r.mods.join('+') : '')).join(',') : '?'}${st?.extra?.length ? ' EXTRA:' + st.extra.map(e => e.key).join(',') : ''}`; }).join(' | ')
    + ' || PB: ' + (A.automation?.pbs || []).map(P => P.warnKey || P.warn || '-').join(',') + ' || MB: ' + (A.automation?.mb?.warnKey || A.automation?.mb?.warn || '-')
    + ' || KITS: ' + (() => { const m = {}; for (const it of A.items.map.values()) if (it.key.startsWith('k:') || (it.key.startsWith('w:') && ['reaper','longshot','ratchet','sabre','stinger'].includes(it.key.slice(2)))) { const k = it.key + '@' + it.state + (it.state === 'free' ? (A.zones.slotAt?.(it.pose.p) ? '/fach' : '/boden') : ''); m[k] = (m[k] || 0) + 1; } return JSON.stringify(m); })()
    + ' || ASM: ' + JSON.stringify({ q: A.automation?.asm?.queue?.length ?? A.automation?.asm?.hopper?.length, w: A.automation?.asm?.warn, cur: !!A.automation?.asm?.cur })
    + ' || staff: ' + (A.staff?.workers || []).map(w => w.role[0] + ':' + (w.task || '-')).join(',');
  A.timeScale = 1;
});
await W(2000); await shot('01-start');
ok(await E(() => __cc.eco.upgradeList().every(u => u.owned)), 'alle Ausbauten gekauft');
ok(await E(() => __cc.eco.staff().every(s => s.n >= 1)), 'alle Rollen eingestellt');
await E(s => { __cc.timeScale = s; }, SCALE);
const t0 = Date.now(), gameEnd = MIN * 60;
let samples = 0, worst = 0, fpsMin = 99, saved = false, nanBad = 0, sunk = 0;
while (true) {
  await W(5000);
  const r = await E(() => {
    const A = __cc, b = __bal, atoms = __atoms(), exp = b.start + b.in - b.out;
    let nan = 0, low = 0;
    for (const it of A.items.map.values()) { const p = it.pose.p; if (!Number.isFinite(p.x + p.y + p.z)) nan++; else if (it.state === 'free' && p.y < -.5) low++; }
    const backWithCases = A.stations.trucks.filter(T => T?.obj && A.eco.S.trucks[T.i]?.status === 'dock' && A.cases.all().some(C => C.truck === T.i)).length;
    return { t: A.eco.S.time, atoms, exp, nan, low, fps: A.fps || 0, paid: b.paid, robbed: b.robbed, money: Math.round(A.eco.S.money), items: A.items.map.size, cases: A.cases.all().length, active: A.eco.contracts().length, backWithCases,
      stuck: A.staff?.stats?.maxStuck ?? 0 };
  });
  if (samples % 2 === 0) { const b = await E(() => { const r = __buyNeeds(); return r ? (r.ok ? 'bestellt' : r.err) : null; }); if (b) console.log('  Bedarf: ' + b); }
  if (samples % 4 === 0) console.log('  DIAG ' + await E(() => __diag()));
  samples++; worst = Math.max(worst, Math.abs(r.atoms - r.exp)); fpsMin = Math.min(fpsMin, r.fps); nanBad += r.nan; sunk = Math.max(sunk, r.low);
  console.log(`  t=${(r.t / 60).toFixed(1)} min · Teile ${r.items} · Kisten ${r.cases} · Aufträge ${r.active} · bezahlt ${r.paid} · Überfälle ${r.robbed} · $${r.money} · Bilanz ${r.atoms}/${r.exp} · fps ${r.fps.toFixed(0)}${r.backWithCases ? ' · LKW ZURÜCK MIT KISTEN ' + r.backWithCases : ''}`);
  if (r.backWithCases) { ok(false, 'Lkw im Dock hat noch angehängte (gelieferte/geraubte) Kisten'); }
  if (!saved && r.t > gameEnd / 2) {
    saved = true;
    const sv = await E(() => { const by = () => { const m = {}; for (const it of __cc.items.map.values()) { const k = it.state + (it.ref?.tote != null || it.ref?.tote === 0 ? '/tote' : ''); m[k] = (m[k] || 0) + 1 + (it.mods?.length || 0); } let c = 0; for (const C of __cc.cases.all()) for (const x of C.contents || []) c += 1 + (x.mods?.length || 0); m.caseContents = c; m.chute = __cc.stations.chuteQueue.length; m.trucks = __cc.cases.all().filter(C => C.truck != null).length; return JSON.stringify(m); }; console.log('VOR ' + by()); setTimeout(() => console.log('NACH ' + by()), 0); const a = __atoms(), aw = __atoms(true), o = __bal.out; __cc.save('3'); const ok = __cc.load('3'); const b = __atoms(), bw = __atoms(true); __bal.out = o; __bal.start += b - a; return { a: aw, b: bw, ok }; });   // Lkw-Ladung unterwegs ist nicht Teil der Welt → nur Startwert anpassen
    ok(sv.ok && Math.abs(sv.a - sv.b) <= 2, `Speichern/Laden im Betrieb: ${sv.a} → ${sv.b} Atome`);
    await shot('02-mid');
  }
  if (r.t >= gameEnd || Date.now() - t0 > 20 * 60 * 1000) { ok(r.paid >= 3, `Aufträge bezahlt: ${r.paid}`); break; }
}
await E(() => { __cc.timeScale = 1; }); await W(1500); await shot('03-end');
ok(worst <= 3, `Warenbilanz: größte Abweichung ${worst} Atome`);
ok(nanBad === 0, 'keine NaN-Positionen'); ok(sunk === 0, `keine Teile unter dem Boden (max ${sunk})`);
ok(errs.length === 0, `keine Seitenfehler (${errs.length})`);
console.log(`  min. fps (Zeitraffer ×${SCALE}, headless): ${fpsMin.toFixed(0)}`);
console.log(fails ? 'PLAY FAIL' : 'PLAY OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
