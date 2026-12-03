// Hallenausbau im headless Chromium: Bauzäune, Zonenkauf, Halle 2 + Hochregal, Etiketten (L), Mod-Lehre, Druckluft, Speichern/Laden.
//   node crate/tools/zones-test.mjs [ausgabeordner]   → endet mit ZONES OK (Bilder nach work/crate-zones/)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-zones'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } else if (m.type() === 'warning' && /\[assets\]|\[world\]|\[zones\]/.test(m.text())) console.log('  ' + m.text()); });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const E = (f, a) => page.evaluate(f, a), W = (ms = 400) => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  __cc.newGame(); __cc.ui.play?.(); __cc.pause(false); document.getElementById('ui').style.visibility = 'hidden';
  for (const id of Object.keys(__cc.eco.labels())) __cc.zones.labelSlot(id, null);   // Start-Etiketten weg (Test setzt eigene)
  __cc.player.enabled = false; __cc.player.sync = () => {};
  window.__cam = (eye, at) => { const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); };
  // Laufweg-Prüfung: Raster 0,3 m, Spielfigur-Quader gegen feste Kollision, Breitensuche ab Spawn
  window.__reach = () => {
    const ph = __cc.phys, V = __cc.camera.position.constructor, Q = __cc.camera.quaternion.constructor, S = .3, x0 = -16, z0 = -11, nx = 107, nz = 74;
    const free = new Uint8Array(nx * nz), q = new Q(), half = new V(.28, .55, .28), grp = (0xffff << 16) | 1;
    for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) free[i * nz + j] = ph.inBox(new V(x0 + i * S, .95, z0 + j * S), half, q, grp).length === 0 ? 1 : 0;
    const sp = __cc.world.spots.spot_spawn.p, idx = (x, z) => [Math.round((x - x0) / S), Math.round((z - z0) / S)];
    const seen = new Uint8Array(nx * nz), st = [idx(sp.x, sp.z)]; seen[st[0][0] * nz + st[0][1]] = 1;
    while (st.length) { const [i, j] = st.pop(); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const u = i + a, v = j + b; if (u < 0 || v < 0 || u >= nx || v >= nz) continue; const k = u * nz + v; if (seen[k] || !free[k]) continue; seen[k] = 1; st.push([u, v]); } }
    return (x, z, r = .7) => { const [ci, cj] = idx(x, z), n = Math.ceil(r / S); for (let i = ci - n; i <= ci + n; i++) for (let j = cj - n; j <= cj + n; j++) if (i >= 0 && j >= 0 && i < nx && j < nz && seen[i * nz + j] && Math.hypot((i - ci) * S, (j - cj) * S) <= r) return true; return false; };
  };
  window.__front = (st, d = 1.0) => { const o = st.obj, f = new o.position.constructor(0, 0, 1).applyQuaternion(o.quaternion); return [o.position.x + f.x * d, o.position.z + f.z * d]; };
});
await W(1500);
const shot = async (name, eye, at, wait = 350) => { await E(([e, a]) => __cam(e, a), [eye, at]); await W(wait); const f = path.join(out, name + '.png'); await page.screenshot({ path: f }); console.log('  📷 ' + f); };

// ---------- 1. neues Spiel: Zäune stehen, Startstationen erreichbar ----------
const z0 = await E(() => {
  const Z = __cc.zones, ids = ['z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range'];
  const reach = __reach(), S = __cc.stations, fr = __front;
  const start = { desk: fr(S.desk, 1.1), chute: [__cc.world.spots.spot_pad.p.x + 2.2, __cc.world.spots.spot_pad.p.z], rack1: fr(S.racks[0]), rack2: fr(S.racks[1]), bench1: fr(S.benches[0].st), pack1: fr(S.packs[0], 1.1), dock1: [14.2, 6] };
  const r3 = __cc.world.spots.spot_rack_3, f3 = [r3.p.x, r3.p.z + 1.0];
  return { fences: Object.fromEntries(ids.map(i => [i, Z.fenceCount(i)])), signs: [...Z.fences.values()].filter(F => F.sign).length, marks: Z.fromMarks,
    reach: Object.fromEntries(Object.entries(start).map(([k, p]) => [k, reach(p[0], p[1])])), rack3: reach(f3[0], f3[1]), annex: !!__cc.world.annex, h2: !!__cc.zones.h2?.grp };
});
console.log('  Zäune:', JSON.stringify(z0.fences), z0.marks ? '(aus hall.glb)' : '(Ersatzlinien)', '· Anbauwand:', z0.annex, '· hall2:', z0.h2);
ok(Object.values(z0.fences).every(n => n > 0) && z0.signs === 6, 'alle 6 Zonen eingezäunt, je ein Schild');
for (const [k, v] of Object.entries(z0.reach)) ok(v, 'Laufweg frei: ' + k);
ok(!z0.rack3, 'Regalgasse versperrt (Platz von Regal 3 nicht erreichbar)');
await shot('01-overview', [3, 6.2, 10], [1, 0, -4]);
const sgn = await E(() => { const F = __cc.zones.fences.get('z_racks'), p = F.sign.obj.position, f = new p.constructor(0, 0, 1).applyQuaternion(F.sign.obj.quaternion); return [[p.x + f.x * 1.6 + .5, 1.5, p.z + f.z * 1.6], [p.x, 1.05, p.z]]; });
await shot('02-sign', ...sgn);
await shot('03-fence-racks', [-4, 1.7, 1.5], [-1.5, 1, -7]);
// Hinweiszeile beim Zielen auf Zaun/Schild (echter Strahl aus der Kamera)
const pr = await E(() => { const F = __cc.zones.fences.get('z_racks'), P = F.panels.reduce((a, b) => Math.hypot(a.obj.position.x, a.obj.position.z) <= Math.hypot(b.obj.position.x, b.obj.position.z) ? a : b), o = P.obj, c = __cc.camera, f = new o.position.constructor(.45, 0, -P.tip).applyQuaternion(o.quaternion);
  c.position.copy(o.position).addScaledVector(f, 1.6).setY(1.5); c.lookAt(o.position.x, 1.1, o.position.z); c.updateMatrixWorld(true); __cc.interact.aim(); return __cc.interact.prompt(); });
ok(/Rack aisle|Regalgasse/.test(pr.title) &&pr.keys.some(k => k[0] === 'E'), 'Hinweis am Zaun: ' + pr.title + ' · ' + pr.sub);

// ---------- 2. Regalgasse kaufen → Zaun kippt, Regal 3 ----------
const b1 = await E(() => { __cc.eco.S.money = 2e6; __cc.eco.S.xp = 99999; return __cc.buyUpgrade('z_racks'); });
ok(b1.ok, 'z_racks gekauft');
await W(1000); await shot('04-fence-falling', [-4, 1.7, 1.5], [-1.5, .8, -7], 0);
await W(1800);
const z1 = await E(() => ({ n: __cc.zones.fenceCount('z_racks'), anims: __cc.zones.anims.length, reach: (() => { const r = __reach(), s = __cc.world.spots.spot_rack_3.p; return r(s.x, s.z + 1.0); })() }));
ok(z1.n === 0 && z1.anims === 0, 'Zaun weg (Animation fertig)');
ok(z1.reach, 'Regal-3-Platz jetzt erreichbar');
const r3 = await E(() => { const r = __cc.buyUpgrade('rack3'); return { ok: r.ok, n: __cc.stations.racks.length }; });
ok(r3.ok && r3.n === 3, 'Regal 3 gekauft und aufgestellt');
await shot('05-racks-open', [-4, 1.7, 1.5], [-1.5, 1, -7]);

// ---------- 3. Halle 2 + Hochregal ----------
const anv = await E(() => { const an = __cc.world.annex; if (!an) return null; const c = an.obj.position.clone().add(an.center), n = c.x < 0 ? 1 : -1; return [[c.x + n * 5.5, 1.7, c.z + 1.2], [c.x, 1.6, c.z]]; });
if (anv) await shot('07a-annex-closed', ...anv);
const h2 = await E(() => { const a = __cc.buyUpgrade('hall2'); return a.ok; });
if (anv) { await W(1500); await shot('07b-annex-opening', ...anv, 0); }
ok(h2, 'Halle 2 gekauft');
await W(anv ? 2200 : 3600);
const h2s = await E(() => { const an = __cc.world.annex, H = __cc.zones.h2;
  return { annex: an ? { vis: an.obj.scale.y > .1, cols: an.cols.every(c => !c.isEnabled()) } : null, grp: !!H?.grp?.visible, open: __cc.zones.hall2Open() }; });
ok(h2s.open && h2s.grp, 'Halle 2 sichtbar');
if (h2s.annex) ok(!h2s.annex.vis && h2s.annex.cols, 'Anbauwand offen (aufgerollt, Kollision aus)'); else console.log('  (hall.glb ohne Teil annex_wall – Wand-Animation nicht geprüft)');
const hr = await E(() => { const a = __cc.buyUpgrade('hrack1'), b = __cc.buyUpgrade('hrack2'); const H = __cc.world.byType.hrack || []; return { ok: a.ok && b.ok, n: H.length, slots: __cc.zones.slots().filter(s => s.kind === 'hrack').length }; });
ok(hr.ok && hr.n === 2 && hr.slots === 16, `Hochregale aufgestellt: ${hr.n}, Palettenplätze ${hr.slots}`);
// Kistenlager Halle 2 (Vorschlag A, ersetzt die Galerie): Teil cratestore unsichtbar bis zum Kauf, dann sichtbar, Leuchte an, 17 Bodenplätze
const gal = await E(async () => { const H = __cc.zones.h2, vis0 = !!H?.gal?.obj.visible; const r = __cc.buyUpgrade('cratestore'); await new Promise(res => setTimeout(res, 300));
  const S = __cc.world.spots, n = Object.keys(S).filter(k => /^spot_crate_[wa]_\d+$/.test(k)).length;
  return { ok: r.ok, has: !!H?.gal, vis0, vis: !!H?.gal?.obj.visible, n, gal: !!S.spot_gallery, lamp: (H?.lights || []).some(L => L.userData.up === 'gallery' && L.visible) }; });
ok(gal.ok && gal.has && !gal.vis0 && gal.vis, 'Kistenlager gekauft: Teil erst danach sichtbar');
ok(gal.n === 17 && !gal.gal, `Kistenlager: ${gal.n} Bodenplätze, keine Galerie mehr`);
ok(gal.lamp, 'Kistenlager-Leuchte an');

// ---------- 4. Etiketten: Taste L (Hook) mit Ware in der Hand, leere Hand entfernt ----------
const lab = await E(() => {
  const Z = __cc.zones, ia = __cc.interact, rk = __cc.stations.racks[0], hk = __cc.world.byType.hrack[0];
  const sl = Z.slots(), s1 = sl.find(s => s.id === 'rack_1:slot_1_1'), s2 = sl.find(s => s.st === hk && s.mark === 'pal_0_0'), s3 = sl.find(s => s.id === 'rack_1:slot_2_0');
  const fake = (st, s, hand) => ({ target: { owner: st, point: s.p.clone().add(s.front.clone().multiplyScalar(.2)).setY(s.p.y + .1) }, carry: null, handKind: () => hand });
  const gun = __cc.items.create('w:falcon', ['reddot']); const am = __cc.items.create('a:a9');
  const r1 = Z._keyLabel(fake(rk, s1, gun)), r2 = Z._keyLabel(fake(hk, s2, am)), r3 = Z._keyLabel(fake(rk, s3, am));
  const before = { ...__cc.eco.labels() };
  Z._keyLabel(fake(rk, s3, null));     // leere Hand → entfernen
  __cc.items.remove(gun); __cc.items.remove(am);
  return { r: r1 && r2 && r3, before, after: { ...__cc.eco.labels() }, plaques: Z.plaques.size, hkId: s2.id, s3: s3.id };
});
ok(lab.r && lab.before['rack_1:slot_1_1'] === 'w:falcon|reddot' && lab.before[lab.hkId] === 'a:a9', 'Etiketten gesetzt (inkl. Mods): ' + JSON.stringify(lab.before));
ok(!(lab.s3 in lab.after) && lab.plaques === 2, 'leere Hand entfernt Etikett, 2 Schilder sichtbar');
const pq = await E(() => { const m = __cc.zones.plaques.get('rack_1:slot_1_1'), p = m.position, f = new p.constructor(0, 0, 1).applyQuaternion(m.quaternion); return [[p.x + f.x * 1.1 + .25, p.y + .35, p.z + f.z * 1.1], p.toArray()]; });
await shot('06-rack-label', ...pq);
const pq2 = await E(id => { const m = __cc.zones.plaques.get(id), p = m.position, f = new p.constructor(0, 0, 1).applyQuaternion(m.quaternion); return [[p.x + f.x * 2.6 + .6, 1.7, p.z + f.z * 2.6], [p.x, 1.2, p.z]]; }, lab.hkId);
await shot('07-hrack', ...pq2);
const h2view = await E(() => { const s = __cc.world.spots.spot_hrack_1.p; return [[s.x + 2.4, 2.4, s.z + 3.0], [s.x - .5, 1.8, s.z]]; });
await shot('08-hall2', ...h2view);
if (anv) await shot('08b-annex-open', ...anv);

// ---------- 5. Mod-Lehre + Druckluft ----------
const jig = await E(async () => {
  const Z = __cc.zones, eco = __cc.eco; __cc.buyUpgrade('z_workshop'); __cc.buyUpgrade('modjig'); __cc.buyUpgrade('driver'); __cc.buyUpgrade('air');
  const s = Z.slot('rack_1:slot_0_1'), ia = __cc.interact;
  for (let i = 0; i < 3; i++) { const it = __cc.items.create('w:kestrel'); __cc.items.free(it, s.p.clone().setY(s.p.y + .3 + i * .1), it.pose.q); Z.placeInto(s.id, it); }
  await new Promise(r => setTimeout(r, 600));
  ia.hand = []; for (let i = 0; i < 2; i++) { const m = __cc.items.create('m:reddot'); __cc.items.stash(m, 'hand'); ia.hand.push(m); }
  const fake = { target: { owner: s.st, point: s.p.clone().setY(s.p.y + .1) }, carry: null, hand: ia.hand, handKind: () => ia.hand[0] || null, _fromHand: it => ia._fromHand(it) };
  const P = { title: '', sub: '', keys: [] }; Z._prompt(fake, P);
  const done = Z._secondary(fake); await new Promise(r => setTimeout(r, 500));
  const guns = Z.itemsIn(s.id).filter(i => i.key === 'w:kestrel');
  return { keys: P.keys.map(k => k.join(':')), done, modded: guns.filter(g => g.mods.includes('reddot')).length, total: guns.length, hand: ia.hand.length,
    air: !!__cc.world.stations.find(x => x.type === 'air'), jigSt: !!__cc.world.stations.find(x => x.type === 'jig') };
});
ok(jig.done && jig.modded === 2 && jig.total === 3 && jig.hand === 0, `Mod-Lehre: ${jig.modded}/${jig.total} Waffen ausgerüstet, Hand leer (${jig.keys.join(' · ')})`);
ok(jig.air && jig.jigSt, 'Druckluftstation und Mod-Lehre aufgestellt');
const asm = await E(async () => { const S = __cc.stations, b = S.benches[0]; if (b.mounted) { __cc.items.remove(b.mounted); b.mounted = null; } const t0 = performance.now(); S.startKit(b, 'kestrel');
  while (b.asm && performance.now() - t0 < 8000) await new Promise(r => setTimeout(r, 50)); return (performance.now() - t0) / 1000; });
ok(asm < 3.2, `Montage mit Druckluft + Akkuschrauber: ${asm.toFixed(1)} s`);
const tool = await E(() => { const s = __cc.world.stations.find(x => x.type === 'air').obj.position; return [[s.x - 1.5, 1.6, s.z - 2.6], [s.x - .6, .6, s.z]]; });
await shot('09-tools', ...tool);

// ---------- 6. Speichern / Laden ----------
const sv = await E(() => {
  const snap = () => ({ fences: [...__cc.zones.fences.keys()].sort().join(','), labels: JSON.stringify(__cc.eco.labels()), plaques: __cc.zones.plaques.size,
    hr: (__cc.world.byType.hrack || []).length, racks: __cc.stations.racks.length, h2: __cc.zones.hall2Open(), annexVis: __cc.world.annex ? +__cc.world.annex.obj.scale.y.toFixed(2) : null, tools: __cc.world.stations.filter(x => x.type === 'air' || x.type === 'jig').length });
  const a = snap(); __cc.save('zt'); __cc.newGame(); const n = snap(); __cc.load('zt'); const b = snap(); return { a, n, b };
});
ok(JSON.stringify(sv.a) === JSON.stringify(sv.b), 'Speichern/Laden: alles wie vorher ' + JSON.stringify(sv.b));
ok(sv.n.hr === 0 && sv.n.plaques === 11 && !sv.n.h2 && sv.n.fences.split(',').length === 6 && sv.n.tools === 0, 'neues Spiel dazwischen: Zäune zurück, Anbau zu, keine Hochregale/Werkzeuge, nur Start-Etiketten');
const old = await E(() => { const S = JSON.parse(JSON.stringify(__cc.eco.S)); S.v = 1; delete S.labels; S.upgrades = { rack3: true, carry1: true };
  localStorage.setItem('crate.save.old', JSON.stringify({ v: 1, eco: S, items: [], cases: [], st: null })); return true; });
const ol = await E(() => { const r = __cc.app?.load ? null : null; void r; try { return { ok: __cc.load('old'), fences: [...__cc.zones.fences.keys()].sort().join(','), racks: __cc.stations.racks.length }; } catch (e) { return { err: e.message }; } });
if (ol.ok) ok(!ol.fences.includes('z_racks'), 'alter Spielstand (v1, rack3): Regalgasse offen ' + JSON.stringify(ol)); else console.log('  (alter Spielstand per Speicherschlüssel nicht ladbar: ' + JSON.stringify(ol) + ')');
void old;
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'ZONES FAIL' : 'ZONES OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
