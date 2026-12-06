// Geheimer Waffenraum (vault.js, assets/vault.glb) im headless Chromium (Leon 02.12.2026):
// Schalter-Buch finden/zielen (Tarnung: Rest des Regals ohne Hinweis), Tür auf/zu samt Kollision, durchgehen ohne Hängenbleiben,
// Tür schließt nie auf eine Figur, Hebel innen, Waffen in die Schränke und wieder heraus (Bestand zählt mit, Reihen ohne Überlappung),
// Munition ins Regal, Geldlager Konto → Raum → Konto mit richtigem Stand, Razzia-Strafe/Polizei sehen den Raum nicht, Laufnetz führt nicht hinein,
// Erfahrung genau einmal, versteckter Knopf unter dem Schreibtisch (im Stehen unsichtbar, kniend sichtbar, Geld + EP), Speichern/Laden
// (auch alte Stände ohne eco.S.vault), Koop-Zustand, Westenständer (Ware 'v:…' falls vorhanden).
//   node crate/tools/vault-test.mjs [ausgabeordner]   → endet mit VAULT OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-vault'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 400) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async name => { await W(350); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png')); };
const st = () => E(() => __cc.vault.state());

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.cine?.introAt?.(999); __cc.eco.S.money = 500000;
  // Hilfen: Spieler an eine Stelle (Welt), Blick auf einen Punkt; Augenhöhe wahlweise
  const A = __cc, V = A.camera.position.constructor;
  window.__vt = {
    V,
    aim(px, pz, t, eye = 1.62) {
      const P = A.player; P.spawn(new V(px, 0, pz), 0); P.eye = eye;
      const dx = t[0] - px, dy = t[1] - eye, dz = t[2] - pz; P.yaw = Math.atan2(-dx, -dz); P.pitch = Math.atan2(dy, Math.hypot(dx, dz)); P.sync(0); A.interact.aim();
      const pr = A.interact.prompt(); return { owner: A.interact.target?.owner?.type || null, grp: A.interact.target?.owner?.grp || null, title: pr.title, sub: pr.sub, keys: pr.keys.map(k => k.join(' ')).join(', ') };
    },
    dl(x, y, z) { return A.vault.door.localToWorld(new V(x, y, z)).toArray(); },   // Tür-lokal → Welt
    rl(x, y, z) { return A.vault.room.localToWorld(new V(x, y, z)).toArray(); },   // Raum-lokal → Welt
    async walk(to, ms = 4000) {
      const sleep = t => new Promise(r => setTimeout(r, t)), P = A.player; let camHit = 0;
      const t0 = performance.now();
      while (performance.now() - t0 < ms) {
        const dx = to[0] - P.pos.x, dz = to[2] - P.pos.z; if (Math.hypot(dx, dz) < .3) break;
        P.yaw = Math.atan2(-dx, -dz); P.keys.KeyW = true; await sleep(40);
        const c = A.camera.position; if (A.phys.inBox({ x: c.x, y: c.y, z: c.z }, { x: .04, y: .04, z: .04 }, { x: 0, y: 0, z: 0, w: 1 }, 0x00010001).some(o => o?.type === 'vault' || o?.type === 'vaultdoor' || o?.type === 'wall')) camHit++;
      }
      P.keys.KeyW = false; await sleep(150);
      return { p: P.pos.toArray().map(v => +v.toFixed(2)), d: +Math.hypot(to[0] - P.pos.x, to[2] - P.pos.z).toFixed(2), camHit };
    },
    give(key, n = 1) { const out = []; for (let i = 0; i < n; i++) { const it = A.items.create(key); A.items.free(it, A.player.pos.clone().setY(1), new A.camera.quaternion.constructor()); if (!A.interact.take(it)) { A.items.remove(it); break; } out.push(it.id); } return out; },
  };
});
await W(800);
let s = await st();
ok(s.ok, 'Waffenraum geladen (vault.glb), Platz ' + (s.fb ? 'Ersatz außen vor der Bürowand' : 'aus den Hallen-Marken') + ', Wandstärke ' + s.t);
ok(!s.open && s.a === 0 && !s.found && s.cash === 0, 'Neues Spiel: Tür zu, nichts gefunden, Geldlager leer');

// ---------- Büro: Tarnung + Schalter-Buch ----------
const officeAt = await E(() => __vt.dl(-.05, 0, 1.4)), book = s.book;
let a = await E(([p, b]) => __vt.aim(p[0], p[2], b), [officeAt, book]);
ok(/Worn-out book|Abgegriffenes Buch/.test(a.title) && /E /.test(a.keys), 'Fadenkreuz auf dem Buch: ' + a.title + ' · ' + a.sub + ' · ' + a.keys);
const plain = await E(([p, b]) => { const r = []; for (const [dx, dy] of [[.25, 0], [-.3, .2], [0, -.45], [.1, .45], [-.2, -.9]]) { const t = __vt.dl(0, 0, 0); const q = __cc.vault.door.localToWorld(__cc.vault.door.worldToLocal(new __vt.V(...b)).add(new __vt.V(dx, dy, 0))).toArray(); r.push(__vt.aim(p[0], p[2], q).title); } return r; }, [officeAt, book]);
ok(plain.every(t => !t), 'Tarnung: Rest des Bücherregals ohne Hinweis ' + JSON.stringify(plain));
await E(([p, b]) => __vt.aim(p[0], p[2], [b[0], b[1] + .05, b[2]]), [officeAt, book]); await shot('01-buero-regal-zu');
// zu: Spieler kommt nicht durch
let wk = await E(async () => { const s = __cc.vault.state(); __cc.player.spawn(new __vt.V(...__vt.dl(-.12, 0, 1.2)), 0); return __vt.walk(__vt.rl(-.12, 0, .3), 2500); });
const inside = p => E(p => __cc.vault.inRoom(new __vt.V(...p)), p);
ok(!(await inside(wk.p)), 'Tür zu: Spieler bleibt im Büro ' + JSON.stringify(wk.p));
// E aufs Buch → Tür öffnet, +300 EP einmal
const xp0 = await E(() => __cc.eco.S.xp);
await E(([p, b]) => { __vt.aim(p[0], p[2], b); __cc.interact.use(); }, [officeAt, book]);
await W(1900); s = await st();
const xp1 = await E(() => __cc.eco.S.xp);
ok(s.open && s.a === 1 && s.found && xp1 - xp0 === 300, `E am Buch: Tür offen (a ${s.a}), gefunden, +${xp1 - xp0} EP`);
await E(([p, b]) => __vt.aim(p[0], p[2], [b[0] - .3, b[1] - .2, b[2] + 1.5]), [officeAt, book]); await shot('02-buero-tuer-offen');
const cols = await E(() => { const A = __cc, D = A.vault.door, V = __vt.V, o = D.localToWorld(new V(-.12, 1.0, 1.0)), d = D.localToWorld(new V(-.12, 1.0, -1)).sub(o).normalize(), h = A.phys.ray(o, d, 2.5);
  const o2 = D.localToWorld(new V(-.5, 1.0, -.6)), d2 = D.localToWorld(new V(1.5, 1.0, -.6)).sub(o2).normalize(), h2 = A.phys.ray(o2, d2, 2.5);
  return { through: h?.owner?.type || null, toi: h ? +h.toi.toFixed(2) : null, leaf: h2?.owner?.type || null }; });
ok(cols.through !== 'vaultdoor' && cols.leaf === 'vaultdoor', 'Kollision folgt dem Türblatt: Öffnung frei, aufgeschwenktes Blatt fest ' + JSON.stringify(cols));
// offen: das aufgeschwenkte Regal (von außen) schließt mit E; zweimal zu/auf: keine weiteren EP
a = await E(p => { const r = __vt.aim(p[0], p[2], __vt.dl(.38, 1.2, -__cc.vault.t / 2 - .5)); __cc.interact.use(); return r; }, officeAt); await W(1800);
ok(/Secret door|Geheimtür/.test(a.title) && /Close|schließen/.test(a.keys), 'Offenes Regal angezielt: ' + a.title + ' · ' + a.keys);
s = await st(); ok(!s.open && s.a === 0, 'E am Buch: Tür wieder zu');
const colZu = await E(() => { const A = __cc, D = A.vault.door, V = __vt.V, o = D.localToWorld(new V(-.12, 1.0, 1.0)), d = D.localToWorld(new V(-.12, 1.0, -1)).sub(o).normalize(), h = A.phys.ray(o, d, 2.5); return h?.owner?.type || null; });
ok(colZu === 'vaultdoor', 'Tür zu: Türblatt versperrt die Öffnung (' + colZu + ')');
await E(([p, b]) => { __vt.aim(p[0], p[2], b); __cc.interact.use(); }, [officeAt, book]); await W(1800);
ok(await E(() => __cc.eco.S.xp) === xp1, 'Erneutes Öffnen: keine weiteren EP');

// ---------- Durchgehen ----------
await E(() => __cc.player.spawn(new __vt.V(...__vt.dl(-.12, 0, 1.3)), 0));
wk = await E(() => __vt.walk(__vt.rl(-.12, 0, 0), 5000));
ok(await inside(wk.p) && wk.d < .45, 'Büro → Raum durch die offene Tür: angekommen ' + JSON.stringify(wk));
const wk2 = await E(() => __vt.walk(__vt.rl(1.0, 0, -.1), 3000));
await E(() => __vt.walk(__vt.rl(-.12, 0, .2), 3000)); await E(() => __vt.walk(__vt.dl(-.12, 0, -__cc.vault.t / 2 - .6), 3000));   // erst vor die Öffnung (wie ein Spieler, nicht schräg durchs offene Türblatt)   // erst vor die Öffnung (wie ein Spieler, nicht schräg durchs offene Türblatt)
const wk3 = await E(() => __vt.walk(__vt.dl(-.12, 0, 1.3), 5000));
ok(!(await inside(wk3.p)) && wk3.d < .45, 'Raum → Büro zurück: angekommen ' + JSON.stringify(wk3));
ok(wk.camHit + wk2.camHit + wk3.camHit === 0, 'Kamera nie in einem Körper (Wand, Tür, Möbel): ' + (wk.camHit + wk2.camHit + wk3.camHit));
// Tür schließt nie auf eine Figur: Spieler steht innen im Schwenkbereich
await E(() => { const p = __vt.dl(-.15, 0, -__cc.vault.t / 2 - .55); __cc.player.spawn(new __vt.V(...p), 0); __cc.vault.setOpen(false); });
await W(1800); s = await st();
ok(s.a > .5 && s.blocked, `Figur im Schwenkbereich: Tür bleibt stehen (a ${s.a}, blockiert ${s.blocked})`);
const pin = await E(() => __cc.player.pos.toArray().map(v => +v.toFixed(2)));
await E(() => __cc.player.spawn(new __vt.V(...__vt.rl(0, 0, -.2)), 0)); await W(1900); s = await st();
ok(s.a === 0 && !s.blocked, 'Figur weg: Tür schließt (a ' + s.a + '), Spieler stand bei ' + JSON.stringify(pin));
// Hebel innen (Raumseite) öffnet; Türblatt-Rückseite schließt
const lev = s.lever;
a = await E(l => __vt.aim(...__vt.rl(-.35, 0, -.3).filter((v, i) => i !== 1), l), lev);
ok(/Door switch|Türschalter/.test(a.title), 'Innen: Hebel angezielt: ' + a.title + ' · ' + a.keys);
await E(() => __cc.interact.use()); await W(1900); s = await st();
ok(s.open && s.a === 1, 'Hebel: Tür offen');
await E(l => __vt.aim(...__vt.rl(-.35, 0, -.3).filter((v, i) => i !== 1), l), lev); await shot('03-innen-hebel');
await E(() => __cc.vault.setOpen(false)); await W(1800);

// ---------- Waffenschränke ----------
const wids = ['vexp9', 'duke45', 'viper', 'hornet', 'kestrel', 'falcon', 'sabre', 'riot', 'longshot', 'marksman'];
const stock0 = await E(() => __cc.automation._stockAll());
const camA = await E(() => { const R = __cc.vault.state().hooks.find(h => h.n === 1); return { stand: __vt.rl(-1.2, 0, .25), row: R.p }; });
a = await E(c => { const p = c.stand; __vt.give('w:vexp9'); return __vt.aim(p[0], p[2], [c.row[0], c.row[1] + .1, c.row[2]]); }, camA);
ok(a.grp === 'cab0' && /Gun safe A|Waffenschrank A/.test(a.title) && /RMB/.test(a.keys), 'Schrank A angezielt (zu): ' + a.title + ' · ' + a.sub + ' · ' + a.keys);
await E(() => __cc.interact.secondary()); await W(900);
s = await st();
ok(s.hung.length === 1 && s.hung[0].ref.vault === 'cab' && s.cabs[0] === 1 && await E(() => __cc.interact.handCount()) === 0, 'Rechtsklick mit Waffe: eingehängt, Schrank öffnet sich ' + JSON.stringify(s.hung[0]?.ref));
// viele Waffen: Reihen füllen, keine Überlappung, Grenze
const fill = await E(ws => { const A = __cc, V = A.vault, res = []; for (let k = 0; k < 4; k++) for (const w of ws) { const it = A.items.create('w:' + w); A.items.stash(it, 'hand'); if (V.hangGun(it, 0)) res.push(w); else { A.items.remove(it); } } return res.length; }, wids);
const rows = await E(() => { const V = __cc.vault, out = {}; for (const it of V.hung()) if (it.ref.vault === 'cab') (out[it.ref.row] ||= []).push([+(it.ref.x - it.K.size.x / 2).toFixed(3), +(it.ref.x + it.K.size.x / 2).toFixed(3), +it.K.size.y.toFixed(3)]); return out; });
const overlap = Object.values(rows).some(r => r.sort((a, b) => a[0] - b[0]).some((x, i) => i && x[0] < r[i - 1][1] - 1e-3)), outside = Object.values(rows).some(r => r.some(x => x[0] < -.65 || x[1] > .65));
ok(fill > 3 && !overlap && !outside, `Schrank A voll mit ${fill + 1} Waffen in ${Object.keys(rows).length} Reihen, ohne Überlappung, innerhalb der Reihe`);
const full = await E(() => { const it = __cc.items.create('w:longshot'); __cc.items.stash(it, 'hand'); const r = __cc.vault.hangGun(it, 0); if (!r) __cc.items.remove(it); return r; });
ok(!full || Object.keys(rows).length < 4, 'Voller Schrank nimmt nichts mehr');
// Waffen innerhalb des Schranks (Glas/Rückwand/Boden nicht durchdrungen)
const inCab = await E(() => { const V = __cc.vault, bad = []; for (const it of V.hung()) { if (it.ref.vault !== 'cab') continue; const c = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p); V.room.worldToLocal(c); const h = it.K.size; if (c.z - h.z / 2 < -1.43 || c.z + h.z / 2 > -.96 || c.y - h.y / 2 < .1 || c.y + h.y / 2 > 2.0) bad.push(it.key); } return bad; });
ok(!inCab.length, 'Alle Waffen im Schrank-Inneren ' + JSON.stringify(inCab));
const stock1 = await E(() => __cc.automation._stockAll());
const nHung = (await st()).hung.length;
ok((stock1['w:vexp9'] || 0) - (stock0['w:vexp9'] || 0) >= 1 && Object.entries(stock1).reduce((n, [k, v]) => n + (k.startsWith('w:') ? v : 0), 0) - Object.entries(stock0).reduce((n, [k, v]) => n + (k.startsWith('w:') ? v : 0), 0) === nHung, `Bestand zählt die ${nHung} eingelagerten Waffen`);
await E(c => __vt.aim(c.stand[0], c.stand[2] + .6, [c.row[0], c.row[1] + .2, c.row[2]]), camA); await shot('04-schrank-a-voll');
// herausnehmen: Linksklick auf eine hängende Waffe
const take = await E(c => { const A = __cc, it = A.vault.hung().find(x => x.ref.vault === 'cab'), cc = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray(); const pr = __vt.aim(c.stand[0], c.stand[2], cc); const tgt = A.interact.tItem()?.id; A.interact.primary(); return { pr, ok: tgt === it.id && it.state === 'hand', n: A.vault.hung().length }; }, camA);
ok(take.ok && take.n === nHung - 1, 'Linksklick: Waffe aus dem Schrank in die Hand (' + take.pr.title + ' · ' + take.pr.keys + ')');
await E(() => { const A = __cc; for (const it of A.interact.allHand()) { A.interact._fromHand(it); A.items.remove(it); } });
// zu: Glastür verdeckt die Waffen; E schließt/öffnet
await E(c => { __vt.aim(c.stand[0], c.stand[2], [c.row[0] + .3, c.row[1] + .1, c.row[2] + .5]); __cc.interact.use(); }, camA); await W(1200);
const glass = await E(c => { const it = __cc.vault.hung().find(x => x.ref.vault === 'cab'), cc = it.K.center.clone().applyQuaternion(it.pose.q).add(it.pose.p).toArray(); __vt.aim(c.stand[0], c.stand[2], cc); return { item: !!__cc.interact.tItem(), cab: __cc.vault.state().cabs[0] }; }, camA);
ok(glass.cab === 0 && !glass.item, 'E: Schrank zu, Glastür davor (Waffe nicht greifbar) ' + JSON.stringify(glass));
await E(() => { __cc.vault.S.cabs[0] = 1; __cc.vault.S.cabs[1] = 1; }); await W(1200);

// ---------- Munitionsregal ----------
const shelf = await E(() => { const s = __cc.vault.state().slots.find(x => x.n === 'slot_1_0'); return { stand: __vt.rl(-1.0, 0, .35), p: s.p }; });
a = await E(c => { __vt.give('a:a9', 3); return __vt.aim(c.stand[0], c.stand[2], [c.p[0], c.p[1] + .06, c.p[2]]); }, shelf);
ok(a.grp === 'shelf' && /RMB/.test(a.keys), 'Regal angezielt: ' + a.title + ' · ' + a.keys);
await E(() => { __cc.interact.secondary(); __cc.interact.secondary(); __cc.interact.secondary(); }); await W(900);
const sh = await E(c => { const A = __cc, its = [...A.items.map.values()].filter(it => it.key === 'a:a9' && it.state === 'free' && A.vault.inRoom(it.pose.p)); return { n: its.length, hand: A.interact.handCount(), stock: A.automation._stockAll()['a:a9'] || 0 }; }, shelf);
ok(sh.n === 3 && sh.hand === 0 && sh.stock >= 3, 'Munition im Regalfach, zählt zum Bestand ' + JSON.stringify(sh));
a = await E(c => { __vt.give('g:p9', 2); __vt.aim(c.stand[0], c.stand[2], [c.p[0], c.p[1] + .06, c.p[2]]); __cc.interact.secondary(); __cc.interact.secondary();
  const A = __cc; return { n: [...A.items.map.values()].filter(it => it.key === 'g:p9' && it.state === 'free' && A.vault.inRoom(it.pose.p)).length, hand: A.interact.handCount() }; }, shelf);
ok(a.n === 2 && a.hand === 0, 'einzelne Magazine ins Munitionsregal ' + JSON.stringify(a));
a = await E(c => { __vt.give('w:viper'); const r = __vt.aim(c.stand[0], c.stand[2], [c.p[0], c.p[1] + .06, c.p[2]]); __cc.interact.secondary(); return { r, hand: __cc.interact.handCount() }; }, shelf);
ok(a.hand === 1, 'Waffe gehört nicht ins Munitionsregal (bleibt in der Hand)');
await E(() => { const A = __cc; for (const it of A.interact.allHand()) { A.interact._fromHand(it); A.items.remove(it); } });

// ---------- Geldlager (Bargeld wird getragen: Büro-Tresor → Hand → Geldkäfig, Leon 06.12.2026) ----------
const cage = await E(() => ({ stand: __vt.rl(1.45, 0, .75), at: __vt.rl(1.45, 1.0, -.3) }));
const safe = await E(() => { const o = __cc.stations.safe.st.obj, f = new __vt.V(0, 0, 1).applyQuaternion(o.quaternion); return { stand: o.position.clone().addScaledVector(f, 1.3).toArray(), at: o.position.clone().setY(.75).toArray() }; });
const m0 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry }));
ok(m0.carry === 0, 'Neues Spiel: kein Bargeld in der Hand');
// Tresor sichtbar: Bündel/Barren gezeichnet (Hüllkugel darf das nicht wegschneiden)
const sv = await E(() => { const s = __cc.stations.safe; return { n: __cc.stations.cashShown, g: __cc.stations.goldShown, culled: s.cash.ims.concat(s.gold.ims).some(im => im.frustumCulled) }; });
ok(sv.n > 0 && !sv.culled, 'Tresor zeigt den Kontostand als Geld (' + sv.n + ' Bündel, ' + sv.g + ' Barren, ohne Frustum-Culling)');
a = await E(c => __vt.aim(c.stand[0], c.stand[2], c.at), safe);
ok(/Safe|Tresor/.test(a.title) && /LMB/.test(a.keys) && /F /.test(a.keys), 'Tresor angezielt: ' + a.title + ' · ' + a.sub + ' · ' + a.keys);
await shot('05a-tresor');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.primary(); }, safe);
let h = await E(() => ({ money: __cc.eco.S.money, carry: __cc.vault.S.carry }));
await W(100); h.held = await E(() => __cc.vault.state().held);
ok(h.money === m0.money - 10000 && h.carry === 10000 && h.held === 1, 'Tresor Linksklick: $10 000 in die Hand ' + JSON.stringify(h));
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.secondary(); }, safe);
h = await E(() => ({ money: __cc.eco.S.money, carry: __cc.vault.S.carry }));
ok(h.money === m0.money && h.carry === 0, 'Tresor Rechtsklick: zurück aufs Konto');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact._hook('key', 'KeyF'); }, safe);
await W(400);
h = await E(() => ({ money: __cc.eco.S.money, carry: __cc.vault.S.carry, held: __cc.vault.state().held, hud: document.querySelector('.h-hand')?.textContent || '' }));
ok(h.money === 0 && h.carry === m0.money && h.held > 0, 'Tresor F: alles in die Hand ($' + h.carry + ', ' + h.held + ' Bündel zu sehen)');
ok(/Cash|Bargeld/.test(h.hud), 'Hand-Anzeige zeigt das Bargeld: ' + h.hud.trim());
a = await E(c => __vt.aim(c.stand[0], c.stand[2], c.at), cage);
ok(a.grp === 'cage' && /Cash storage|Geldlager/.test(a.title) && /E (Store everything|Alles einlagern)/.test(a.keys), 'Geldkäfig angezielt: ' + a.title + ' · ' + a.sub + ' · ' + a.keys);
await shot('05-geldlager-hand');
await E(() => __cc.interact.use()); await W(300);
let m1 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry, shown: __cc.vault.state().cashShown }));
ok(m1.carry === 0 && m1.cash === m0.money + m0.cash && m1.shown === Math.ceil(m1.cash / 10000), `E: getragenes Geld eingelagert ($${m1.cash}, ${m1.shown} Bündel sichtbar)`);
await E(() => __cc.interact.use()); await W(100);
ok(await E(() => __cc.vault.S.cash) === m1.cash, 'E ohne Bargeld in der Hand: nichts passiert (kein Fernzugriff aufs Konto)');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.primary(); __cc.interact.primary(); }, cage);
let m2 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry }));
ok(m2.carry === 20000 && m2.cash === m1.cash - 20000 && m2.money === 0, 'Linksklick ×2: $20 000 in die Hand');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.secondary(); }, cage);
m2 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry }));
ok(m2.carry === 10000 && m2.cash === m1.cash - 10000, 'Rechtsklick: $10 000 wieder hinein');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.use(); }, safe);
m2 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry }));
ok(m2.carry === 0 && m2.money === 10000, 'Tresor E: getragenes Geld zurück aufs Konto ($' + m2.money + ')');
// Razzia: Strafe nur vom Konto, Geldlager bleibt
const raid = await E(() => { const e = __cc.eco, S = e.S, cash = __cc.vault.S.cash, m = S.money; S.heat = 999; S.patrolAt = S.time; const r0 = e.rand; e.rand = () => 0; e.update(.01); e.rand = r0; return { fine: m - S.money, m, cash0: cash, cash1: __cc.vault.S.cash }; });
ok(raid.cash1 === raid.cash0 && raid.fine <= Math.ceil(raid.m * .1) + 1, 'Razzia: Strafe ' + raid.fine + ' $ nur vom Konto, Geldlager unberührt ($' + raid.cash1 + ')');
await E(c => __vt.aim(c.stand[0] - .5, c.stand[2] + .3, [c.at[0], c.at[1] - .3, c.at[2]]), cage); await shot('06-geldlager-voll');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact._hook('key', 'KeyF'); }, cage);
const m3 = await E(() => ({ money: __cc.eco.S.money, cash: __cc.vault.S.cash, carry: __cc.vault.S.carry }));
ok(m3.cash === 0 && m3.carry === raid.cash1, 'F: alles aus dem Lager in die Hand ($' + m3.carry + ')');
await E(c => { __vt.aim(c.stand[0], c.stand[2], c.at); __cc.interact.use(); }, safe);
ok(await E(() => __cc.vault.S.carry) === 0, 'zurück in den Tresor getragen');
await E(() => { __cc.eco.S.money = 300000; __cc.vault.deposit(150000); __cc.vault.S.carry = 25000; });

// ---------- Polizei / Laufnetz ----------
const pol = await E(() => { const A = __cc, V = A.vault, it = A.items.create('d:haze'); A.items.free(it, new __vt.V(...__vt.rl(0, .3, -.2)), new A.camera.quaternion.constructor()); V.setOpen(false); V.a = 0;
  const closed = A.police.contraband().includes(it); V.a = 1; const open = A.police.contraband().includes(it); V.a = 0; A.items.remove(it);
  const nav = A.staff?.nav, path = nav?.path?.(new __vt.V(...__vt.dl(0, 0, 1.4)), new __vt.V(...__vt.rl(0, 0, 0)));
  const end = path?.length ? path[path.length - 1] : null; return { closed, open, nav: !!nav, pathIn: !!end && V.inRoom(end) }; });
ok(!pol.closed && pol.open, 'Razzia: Ware im Raum bei geschlossener Tür unsichtbar, bei offener sichtbar ' + JSON.stringify(pol));
ok(!pol.nav || !pol.pathIn, 'Laufnetz führt nicht in den geschlossenen Raum (Personal/Polizei)');

// ---------- Westenständer ----------
const vest = await E(() => { const A = __cc; let key = null; try { for (const k of ['v:1', 'v:2', 'v:light', 'v:iii', 'v:iiia']) { try { A.items.create(k); key = k; break; } catch (e) { /* weiter */ } } } catch (e) { /* */ }
  for (const it of [...A.items.map.values()]) if (it.key === key && it.state === 'none') A.items.remove(it);
  return { key, hooks: A.vault.state().vests.length }; });
ok(vest.hooks === 4, 'Westenständer mit 4 Bügeln (vest_0…3)');
if (vest.key) {
  const vr = await E(k => { const A = __cc, V = A.vault; let ev = null; A.on((n, d) => { if (n === 'vestEquip') ev = d?.id; }); const it = A.items.create(k); A.items.stash(it, 'hand'); const r = V.hangVest(it); const p = V.state().vests[0].p; return { r, ev, ref: it.ref }; }, vest.key);
  ok(vr.r && vr.ref?.vault === 'vest', 'Weste ' + vest.key + ' am Bügel ' + JSON.stringify(vr.ref));
} else console.log('  (Westen-Ware v:… gibt es in diesem Stand noch nicht – Einhängen übersprungen; Logik vault.hangVest/_placeVest, E → app.events(\'vestEquip\', it))');

// ---------- Ansichten ----------
await E(() => __cc.vault.setOpen(true)); await W(1800);
await E(() => __vt.aim(...__vt.rl(.3, 0, 1.15).filter((v, i) => i !== 1), __vt.rl(-.6, 1.0, -1.4))); await shot('07-raum-schraenke');
await E(() => __vt.aim(...__vt.rl(-.6, 0, -.2).filter((v, i) => i !== 1), __vt.rl(1.9, 1.1, -.2))); await shot('08-raum-westen-tisch');
await E(() => __vt.aim(...__vt.rl(1.3, 0, -.1).filter((v, i) => i !== 1), __vt.rl(-1.9, .9, .6))); await shot('09-raum-regal-tuer');

// ---------- Versteckter Knopf ----------
const btn = await E(() => {
  const A = __cc, S = A.secret, desk = A.stations.desk.obj, V = __vt.V, c = S._pose().c, seen = [];
  for (const r of [.9, 1.3, 1.8, 2.4, 3.0]) for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2, e = desk.localToWorld(new V(Math.cos(a) * r, 1.62, Math.sin(a) * r)); if (S.visible(e)) seen.push([r, k]); }
  const kneel = desk.localToWorld(new V(-.6, .62, 1.35));
  return { seen, kneel: S.visible(kneel), c: c.toArray(), stand: desk.localToWorld(new V(-.6, 0, 1.35)).toArray() };
});
ok(!btn.seen.length, 'Knopf im Stehen von nirgends sichtbar (120 Augenpunkte rund um den Schreibtisch) ' + JSON.stringify(btn.seen.slice(0, 4)));
ok(btn.kneel, 'Knopf kniend schräg von vorn sichtbar');
a = await E(b => __vt.aim(b.stand[0], b.stand[2], b.c, 1.62), btn);
ok(!/button|Knopf/.test(a.title), 'Im Stehen direkt darauf gezielt: kein Hinweis (' + (a.title || '–') + ')');
const kn = await E(async b => { const A = __cc, P = A.player; P.spawn(new __vt.V(b.stand[0], 0, b.stand[2]), 0); P.keys.KeyC = true; await new Promise(r => setTimeout(r, 900)); const eye = +P.eye.toFixed(2);
  const dx = b.c[0] - b.stand[0], dz = b.c[2] - b.stand[2], dy = b.c[1] - eye; P.yaw = Math.atan2(-dx, -dz); P.pitch = Math.atan2(dy, Math.hypot(dx, dz)); P.sync(0); A.interact.aim(); const pr = A.interact.prompt(); return { eye, title: pr.title }; }, btn);
ok(kn.eye < .7 && /button|Knopf/.test(kn.title), `C halten: Augenhöhe ${kn.eye} m, Knopf angezielt (${kn.title})`);
await shot('10-knopf-kniend');
const press = await E(() => { const A = __cc, m = A.eco.S.money, x = A.eco.S.xp; A.interact.use(); const r1 = { dm: A.eco.S.money - m, dx: A.eco.S.xp - x }; A.time += 1; const m2 = A.eco.S.money, x2 = A.eco.S.xp; A.interact.use(); return { ...r1, dm2: A.eco.S.money - m2, dx2: A.eco.S.xp - x2, btn: A.vault.S.btn }; });
ok(press.dm === 100000 && press.dx === 500 && press.btn, 'Knopf: +$100 000 und +500 EP beim ersten Fund');
ok(press.dm2 === 100000 && press.dx2 === 0, 'Gleich nochmal: Geld ja, keine EP (höchstens alle 60 s Spielzeit)');
await E(() => { __cc.player.keys.KeyC = false; }); await W(600);
ok(await E(() => __cc.player.eye) > 1.55, 'C los: wieder Stehhöhe');

// ---------- Speichern / Laden ----------
const before = await E(() => { const A = __cc; A.vault.setOpen(true); A.vault.a = 1; A.save('vaulttest'); return { cash: A.vault.S.cash, carry: A.vault.S.carry, hung: A.vault.hung().map(it => [it.key, it.ref.row, it.ref.x, ...it.pose.p.toArray()]).sort((p, q) => (p.join() < q.join() ? -1 : 1)), found: A.vault.S.found, btn: A.vault.S.btn }; });
await E(() => { const A = __cc; A.vault.withdraw(A.vault.S.cash); A.vault.S.carry = 0; for (const it of A.vault.hung()) A.items.remove(it); A.vault.setOpen(false); });
ok(await E(() => __cc.load('vaulttest')), 'Spielstand geladen');
await W(1200);
const after = await E(() => { const A = __cc; return { cash: A.vault.S.cash, carry: A.vault.S.carry, hung: A.vault.hung().map(it => [it.key, it.ref.row, it.ref.x, ...it.pose.p.toArray()]).sort((p, q) => (p.join() < q.join() ? -1 : 1)), found: A.vault.S.found, btn: A.vault.S.btn, open: A.vault.S.open, a: A.vault.a }; });
const sameHung = after.hung.length === before.hung.length && after.hung.every((h, i) => h.slice(0, 3).join() === before.hung[i].slice(0, 3).join() && h.slice(3).every((v, j) => Math.abs(v - before.hung[i][3 + j]) < .002));   // Lage auf 2 mm
ok(after.cash === before.cash && after.carry === 25000 && before.carry === 25000 && sameHung && after.found && after.btn && after.open && after.a === 1, `Laden: Geldlager $${after.cash}, ${after.hung.length} Waffen an ihren Plätzen, Tür offen, Fundstatus erhalten`);
// alter Stand ohne eco.S.vault
const old = await E(() => { const A = __cc, d = A.snapshot(); delete d.eco.vault; for (const s of d.items) if (s.ref?.vault) s.ref = null; d.items = d.items.filter(s => !(s.s === 'display' && !s.ref)); A.applySnapshot(d); const s = A.vault.state(); return { ok: s.ok, open: s.open, cash: s.cash, a: s.a, found: s.found }; });
ok(old.ok && !old.open && old.cash === 0 && old.a === 0 && !old.found, 'Alter Stand ohne Waffenraum-Daten lädt: Tür zu, Lager leer ' + JSON.stringify(old));

// ---------- Koop ----------
const co = await E(async () => { const A = __cc, sleep = t => new Promise(r => setTimeout(r, t));
  const snap = JSON.parse(JSON.stringify(A.eco.S)); snap.vault = { ...(snap.vault || {}), open: true, cash: 70000, cabs: [1, 0] };
  A.coop.role = 'guest'; const tg = A.vault.toggle('book'); A.coop.role = null;   // nur kurz: Gast schaltet nicht selbst
  const { time, ...rest } = snap; A.eco.S = Object.assign(rest, { time: A.eco.S.time });
  const t0 = A.time; for (let k = 0; k < 100 && A.time - t0 < 1.9; k++) await sleep(100);   // Spielzeit abwarten (unter Last läuft sie langsamer als die Uhr)
  const r = { tg, a: A.vault.a, shown: A.vault.state().cashShown, cab: +A.vault.cab[0].toFixed(2) };
  A.coop.role = null; return r; });
ok(!co.tg && co.a === 1 && co.shown === 7 && co.cab === 1, 'Koop-Gast: schaltet nicht selbst (Host entscheidet), Tür/Geld/Schranktür folgen dem Zustand vom Host ' + JSON.stringify(co));

console.log(fails ? `VAULT FEHLER (${fails})` : 'VAULT OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
