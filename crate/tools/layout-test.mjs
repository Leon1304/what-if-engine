// Hallen-Ordnung (Vorschlag A, 02.12.2026) im headless Chromium, voll ausgebaut (alle Ausbauten inkl. Halle 2 + Kistenlager):
//  · alle Plätze/Marken des Umbaus vorhanden (Füll-, Paletten-, Kisten-, Stapler-, Geheimraum-, Tür-, Container-Marken …)
//  · Stapler (Breite 1,15 m + Rand) kommt vom Parkplatz über die Nordachse in Halle 2 und zu allen Anfahrpunkten
//    (Füllplätze von Norden, Bereitstellung, Kistenlager-Bodenplätze, Bereitstellung/Parkplatz Halle 2)
//  · keine Überschneidungen: Grundflächen der Plätze untereinander und mit Stationen, Plätze frei von fester Kollision
//  · Fußwege (hall_free.json walk_*) mindestens 1,2 m breit frei
//  · alle Standplätze (Personal, Füll-, Recycling-, Leergut-, Werkbank-, Tür-, Container-Plätze) haben einen Weg zu Spieler-Start und Abladeplatz
//  · Geheimraum: vom Büro aus begehbar (Laufweg durch die Öffnung), Personentür zum Hof öffnet für den Spieler und das Personal-Netz verbindet innen/außen
//   node crate/tools/layout-test.mjs [ausgabeordner]   → endet mit LAYOUT OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = process.argv.slice(2);
const out = path.resolve(args.find(a => !a.startsWith('--')) || 'work/crate-layout'); fs.mkdirSync(out, { recursive: true });
const FREE = JSON.parse(fs.readFileSync(path.join(ROOT, 'blender/hall_free.json'), 'utf8'));
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text().slice(0, 300)); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
await page.goto(`http://localhost:${srv.address().port}/index.html?net=local`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
const W = ms => new Promise(r => setTimeout(r, ms));
// ---------- 0) Neues Spiel ohne Ausbauten: Hoftür von Anfang an (Leon 03.12.2026) ----------
// Bauzaun Tor 3 steht, trotzdem führt ein Gang zwischen Zaun und Schießstand-Bucht zur Tür; Spieler läuft vom Hallengang durch die Tür
// auf den Hof, Wegenetz (Personal) Halle → Tür innen (ohne Umweg über den Hof) → Tür außen → Müllcontainer.
await page.evaluate(() => { const A = __cc; A.newGame(); A.ui.play?.(); A.ui.tut?.skip?.(); A.cine?.introAt?.(999); A.pause(false); });
await W(2500);
const fy = await page.evaluate(async () => {
  const A = __cc, S = A.world.spots, V = A.camera.position.constructor, nav = A.staff.nav, D = A.hallDoor;
  if (!D?.D || !S.spot_door_yard) return { none: true };
  const f = new V(0, 0, 1).applyQuaternion(S.spot_door_yard.q).setY(0).normalize(), mid = S.spot_door_yard.p.clone().setY(0);
  const inP = nav.nearFree(mid.clone().addScaledVector(f, -1.0), .26, 1), outP = nav.nearFree(mid.clone().addScaledVector(f, 1.2), .26, 1);
  const start = S.spot_spawn.p.clone().setY(0), du = S.spot_dumpster;
  const dump = du ? nav.approach(du.p.clone().setY(0), new V(0, 0, 1).applyQuaternion(du.q).setY(0).normalize(), .3, 1.6) || nav.nearFree(du.p.clone().setY(0), .26, 1.6) : null;
  const wallX = mid.x - .21;                                                         // Innenfläche Ostwand
  const pIn = inP && nav.path(start, inP), pOut = inP && outP && nav.path(inP, outP), pDu = outP && dump && nav.path(outP, dump);
  const outside = pIn ? pIn.filter(q => q.x > wallX + .05).length : -1;             // Weg zur Tür innen darf nicht über den Hof/die Tore laufen
  // Spieler läuft vom Hallengang (vor der Schießstand-Bucht) den Weg entlang zur Tür hinaus
  const from = nav.nearFree(new V(9.0, 0, -6.4), .3, 1.5), walk = from && nav.path(from, outP);
  let reached = false, opened = false, end = null;
  if (walk) {
    A.player.spawn(from, Math.PI / 2); await new Promise(r => setTimeout(r, 200));
    const t0 = performance.now();
    for (const q of walk) while (performance.now() - t0 < 25000) { const p = A.player.pos, dx = q.x - p.x, dz = q.z - p.z; if (Math.hypot(dx, dz) < .35) break; A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; opened ||= D.state().open; await new Promise(r => setTimeout(r, 40)); }
    A.player.keys.KeyW = false; await new Promise(r => setTimeout(r, 200));
    reached = A.player.pos.clone().setY(0).distanceTo(outP) < .6; end = A.player.pos.toArray().map(v => +v.toFixed(2));
    A.player.spawn(start, 0);
  }
  return { fence: A.zones.fenceCount('z_dock3'), has: A.eco.has('z_dock3'), locked: D.state().locked, inP: !!inP, outP: !!outP, dump: !!dump,
           pIn: !!pIn, pOut: !!pOut, pDu: !!pDu, outside, walk: walk && walk.map(v => v.x.toFixed(1) + ',' + v.z.toFixed(1)).join(' '), reached, opened, at: end };
});
ok(!fy.none, 'neues Spiel: Hoftür geladen');
ok(!fy.has && fy.fence > 0 && !fy.locked, `neues Spiel: Tor 3 gesperrt (Bauzaun ${fy.fence} Felder), Hoftür trotzdem offen`);
ok(fy.pIn && fy.outside === 0, `neues Spiel: Wegenetz Spieler-Start → Hoftür innen durch die Halle (Punkte draußen: ${fy.outside})`);
ok(fy.pOut && fy.pDu, `neues Spiel: Weg durch die Hoftür und weiter zum Müllcontainer (Tür ${fy.pOut}, Container ${fy.pDu})`);
ok(fy.walk && fy.reached && fy.opened, `neues Spiel: Spieler läuft vom Hallengang durch den Gang am Bauzaun und die Tür auf den Hof (an ${fy.at}` + (fy.reached ? ')' : `, Weg ${fy.walk})`));
// neues Spiel, alles kaufen
await page.evaluate(() => {
  const A = __cc; A.newGame(); A.ui.play?.(); A.ui.tut?.skip?.(); A.cine?.introAt?.(999); A.pause(false);
  A.eco.S.money = 1e8; A.eco.S.xp = 1e9;
  for (let k = 0; k < 3; k++) for (const id of ['z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range', 'hall2', 'cratestore', 'forklift', 'jack', 'cart', 'bench2', 'pack2', 'pack3',
    'rack3', 'rack4', 'rack5', 'rack6', 'air', 'modjig', 'belt', 'sorter', 'assembler', 'modbot', 'packbot', 'loader', 'hrack1', 'hrack2', 'hrack3', 'hrack4', 'hrack5', 'hrack6', 'hrack7', 'hrack8', 'range', 'wall2', 'neon'])
    try { A.buyUpgrade(id); } catch (e) {}
  A.refresh();
});
await W(2500);
const own = await page.evaluate(() => ['hall2', 'cratestore', 'z_dock3', 'forklift', 'z_workshop'].filter(u => !__cc.eco.has(u)));
ok(!own.length, 'voll ausgebaut' + (own.length ? ' – fehlt: ' + own.join(', ') : ''));

// ---------- 1) Marken ----------
const NEED = ['spot_fill_w', 'spot_fill_a', 'spot_fill_w_spare', 'spot_fill_a_spare', ...[1, 2, 3, 4].map(i => 'spot_stage_' + i), 'spot_returns', 'spot_recycle', 'spot_jig',
  ...[1, 2, 3].map(i => 'spot_packbot_' + i), 'spot_bench_1', 'spot_bench_2', 'spot_forklift', 'spot_forklift_h2', ...[1, 2, 3].map(i => 'spot_stage_h2_' + i),
  ...Array.from({ length: 9 }, (_, i) => 'spot_crate_w_' + (i + 1)), ...Array.from({ length: 8 }, (_, i) => 'spot_crate_a_' + (i + 1)), 'spot_cratestore',
  'spot_vault', 'spot_vault_door', 'spot_door_yard', 'spot_dumpster', 'spot_assembler', 'spot_sorter', 'spot_air', 'spot_modbot', 'spot_desk',
  // Hallen-Ereignisse (EVENTS-HALL.md) und Verteidigung (Putzecke)
  'spot_sink', 'spot_fusebox', ...[1, 2, 3, 4].map(i => 'spot_emerg_' + i), 'spot_radio_break', 'spot_radio_office', 'spot_whiteboard', 'spot_catbed', 'spot_catbowl', 'spot_cake'];
const missing = await page.evaluate(N => N.filter(n => !__cc.world.spots[n]), NEED);
ok(!missing.length, `alle ${NEED.length} Marken vorhanden` + (missing.length ? ' – fehlt: ' + missing.join(', ') : ''));
ok(await page.evaluate(() => !__cc.world.spots.spot_gallery), 'keine Galerie-Marke mehr');

// ---------- 2) Stapler-Wege (Raster mit Fahrzeugbreite) ----------
const fk = await page.evaluate(() => {
  const A = __cc, nav = A.staff.nav, S = A.world.spots, V = A.camera.position.constructor;
  const R = .66, C = .2, x0 = -36.2, x1 = 16.0, z0 = -11.0, z1 = 11.0, nx = Math.ceil((x1 - x0) / C), nz = Math.ceil((z1 - z0) / C);
  const free = new Uint8Array(nx * nz), p = new V();
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) free[i + j * nx] = nav.free(p.set(x0 + (i + .5) * C, 0, z0 + (j + .5) * C), R) ? 1 : 0;
  const cell = (x, z) => { const i = Math.floor((x - x0) / C), j = Math.floor((z - z0) / C); return i < 0 || j < 0 || i >= nx || j >= nz ? -1 : i + j * nx; };
  // Erreichbarkeit vom Stapler-Parkplatz (Halle 1)
  const st = S.spot_forklift.p, seen = new Uint8Array(nx * nz), q = [];
  let s0 = cell(st.x, st.z); if (!free[s0]) { for (let r = 1; r < 8 && !free[s0]; r++) for (const [dx, dz] of [[r, 0], [-r, 0], [0, r], [0, -r]]) { const c = cell(st.x + dx * C, st.z + dz * C); if (c >= 0 && free[c]) { s0 = c; break; } } }
  if (free[s0]) { seen[s0] = 1; q.push(s0); }
  while (q.length) { const c = q.pop(), i = c % nx, j = (c - i) / nx; for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const a = i + di, b = j + dj; if (a < 0 || b < 0 || a >= nx || b >= nz) continue; const n = a + b * nx; if (free[n] && !seen[n]) { seen[n] = 1; q.push(n); } } }
  const fwd = s => new V(0, 0, 1).applyQuaternion(s.q);   // lokale +z (three) = Vorderseite
  const near = (x, z) => { for (let r = 0; r <= 2; r++) for (let dz = -r; dz <= r; dz++) for (let dx = -r; dx <= r; dx++) { const c = cell(x + dx * C, z + dz * C); if (c >= 0 && seen[c]) return true; } return false; };
  const T = [];
  // Füllplätze: Stapler nimmt von Norden (−z three) auf, Abstand halbe Tiefe + 1,4 m
  for (const k of ['w', 'a']) { const s = S['spot_fill_' + k]; T.push(['fill_' + k, s.p.x, s.p.z - 2.0]); }
  for (let i = 1; i <= 4; i++) { const s = S['spot_stage_' + i]; T.push(['stage_' + i, s.p.x, s.p.z - 1.9]); }
  for (let i = 1; i <= 9; i++) { const s = S['spot_crate_w_' + i], f = fwd(s); T.push(['crate_w_' + i, s.p.x + f.x * 1.9, s.p.z + f.z * 1.9]); }
  for (let i = 1; i <= 8; i++) { const s = S['spot_crate_a_' + i], f = fwd(s); T.push(['crate_a_' + i, s.p.x + f.x * 1.9, s.p.z + f.z * 1.9]); }
  for (let i = 1; i <= 3; i++) { const s = S['spot_stage_h2_' + i]; T.push(['stage_h2_' + i, s.p.x - 1.9, s.p.z]); }
  T.push(['park_h2', S.spot_forklift_h2.p.x, S.spot_forklift_h2.p.z]);
  T.push(['durchbruch', -16.2, -8.2]);
  return { start: !!free[s0], bad: T.filter(([n, x, z]) => !near(x, z)).map(t => t[0] + ` (${t[1].toFixed(1)}, ${t[2].toFixed(1)})`), n: T.length };
});
ok(fk.start, 'Stapler-Parkplatz Halle 1 im Raster frei');
ok(!fk.bad.length, `Stapler erreicht alle ${fk.n} Anfahrpunkte über die Nordachse` + (fk.bad.length ? ' – nicht: ' + fk.bad.join(', ') : ''));

// ---------- 3) Überschneidungen ----------
const ov = await page.evaluate(() => {
  const A = __cc, S = A.world.spots, nav = A.staff.nav, V = A.camera.position.constructor;
  const parse = v => { try { return typeof v === 'string' ? JSON.parse(v) : v; } catch (e) { return null; } };
  const rect = (n, w, d) => { const s = S[n]; if (!s) return null; const x = new V(1, 0, 0).applyQuaternion(s.q), z = new V(0, 0, 1).applyQuaternion(s.q);
    return { n, c: s.p.clone().setY(0), ax: [x, z], h: [w / 2, d / 2] }; };
  const R = [];
  for (const [n, s] of Object.entries(S)) {
    if (!/^spot_(fill_[wa]|stage_|crate_[wa]_|returns|recycle|forklift|dumpster|vault$)/.test(n)) continue;
    const f = parse(s.ud?.foot); let w = 0, d = 0;
    if (Array.isArray(f)) [w, d] = f; else if (s.ud?.w && s.ud?.d) [w, d] = [+s.ud.w, +s.ud.d]; else if (/stage/.test(n)) [w, d] = [1.2, .8]; else continue;
    if (/^spot_vault$/.test(n)) [w, d] = [+s.ud.d, +s.ud.w];
    R.push(rect(n, w, d));
  }
  const sep = (a, b) => { for (const ax of [...a.ax, ...b.ax]) { const t = b.c.clone().sub(a.c), r = Math.abs(t.dot(ax)), ra = a.h[0] * Math.abs(a.ax[0].dot(ax)) + a.h[1] * Math.abs(a.ax[1].dot(ax)), rb = b.h[0] * Math.abs(b.ax[0].dot(ax)) + b.h[1] * Math.abs(b.ax[1].dot(ax)); if (r > ra + rb - .01) return true; } return false; };
  const bad = [];
  for (let i = 0; i < R.length; i++) for (let j = i + 1; j < R.length; j++) if (!sep(R[i], R[j]) && !(/forklift/.test(R[i].n) && /forklift/.test(R[j].n))) bad.push(R[i].n + ' × ' + R[j].n);
  // Stationen (Möbel/Maschinen) gegen die Platz-Rechtecke
  const P = new V();
  for (const st of A.world.stations) {
    if (!st.obj) continue; P.copy(st.obj.position).setY(0);
    for (const r of R) { if (/forklift|vault/.test(r.n) || st.spot === r.n) continue; const t = P.clone().sub(r.c); if (Math.abs(t.dot(r.ax[0])) < r.h[0] - .05 && Math.abs(t.dot(r.ax[1])) < r.h[1] - .05) bad.push(`Station ${st.type} (${st.spot}) in ${r.n}`); }
  }
  // Plätze frei von fester Hallen-Kollision (Mitte, Personen-Radius)
  // (Plätze, auf denen ihre eigene Station steht – Leergut-Box, Recycling –, sind natürlich belegt: dort zählt Abschnitt 6, Weg zum Standplatz)
  const own = new Set(A.world.stations.filter(st => st.obj && st.spot).map(st => st.spot));
  const blocked = R.filter(r => !/vault/.test(r.n) && !own.has(r.n) && !nav.free(r.c, .2)).map(r => r.n);
  return { n: R.length, bad, blocked };
});
ok(!ov.bad.length, `${ov.n} Platz-Grundflächen ohne Überschneidung` + (ov.bad.length ? ' – ' + ov.bad.slice(0, 12).join('; ') : ''));
ok(!ov.blocked.length, 'Plätze frei von fester Kollision' + (ov.blocked.length ? ' – ' + ov.blocked.join(', ') : ''));

// ---------- 4) Fußwege ≥ 1,2 m ----------
const walks = [];
(function walk(v, nm) {
  if (Array.isArray(v)) { for (const w of v) walk(w, nm); return; }
  if (v && typeof v === 'object') { if (v.name && Array.isArray(v.r) && /^walk_/.test(v.name)) walks.push(v); else for (const [k, w] of Object.entries(v)) walk(w, k); }
})(FREE, '');
const wr = await page.evaluate(L => {
  const nav = __cc.staff.nav, V = __cc.camera.position.constructor, bad = [];
  for (const w of L) {
    const [x0, y0, x1, y1] = w.r, wx = Math.abs(x1 - x0), wy = Math.abs(y1 - y0), along = wx >= wy;
    if (Math.min(wx, wy) < 1.19) { bad.push(`${w.name}: nur ${Math.min(wx, wy).toFixed(2)} m breit`); continue; }
    // Mittellinie in 0,25-m-Schritten: Quader 1,2 m (Halbmaß 0,6) frei von fester Kollision (three z = −y)
    const n = Math.ceil(Math.max(wx, wy) / .25); let blocked = 0;
    for (let i = 1; i < n; i++) { const t = i / n, x = along ? x0 + (x1 - x0) * t : (x0 + x1) / 2, y = along ? (y0 + y1) / 2 : y0 + (y1 - y0) * t; if (!nav.free(new V(x, 0, -y), .6)) blocked++; }
    if (blocked) bad.push(`${w.name}: ${blocked} Stellen enger als 1,2 m`);
  }
  return { n: L.length, bad };
}, walks);
ok(wr.n >= 4 && !wr.bad.length, `${wr.n} Fußwege ≥ 1,2 m frei` + (wr.bad.length ? ' – ' + wr.bad.join('; ') : ''));

// ---------- 5) Geheimraum + Hoftür ----------
// (Geheimtür offen: geschlossen ist der Raum absichtlich abgeschlossen)
const openVault = open => page.evaluate(async o => { const VA = __cc.vault; if (!VA?.ok) return; VA.setOpen(o); for (let i = 0; i < 40 && VA.doorOpen() !== o; i++) await new Promise(r => setTimeout(r, 100)); await new Promise(r => setTimeout(r, 1800)); }, open);
await openVault(true);
const vt = await page.evaluate(() => {
  const A = __cc, S = A.world.spots, nav = A.staff.nav, V = A.camera.position.constructor;
  const v = S.spot_vault, d = S.spot_vault_door, f = new V(0, 0, 1).applyQuaternion(v.q);
  // +z zeigt auf die Wand mit der Öffnung (Osten), die Öffnung liegt innerhalb der Raumbreite
  const t = d.p.clone().sub(v.p).setY(0), side = new V(1, 0, 0).applyQuaternion(v.q), towardDoor = f.x, lateral = Math.abs(t.dot(side));
  const office = d.p.clone().setY(0).addScaledVector(new V(0, 0, 1).applyQuaternion(d.q), .9);   // vor der Öffnung im Büro
  const inside = nav.free(v.p.clone().setY(0), .3), path = nav.free(office, .25) && nav.path(office, v.p.clone());
  // vor der Geheimtür im Büro 1,2 m frei (Breite der Öffnung): Quader ±0,45 m um Punkte 0,7…1,25 m vor der Wandmitte
  const fz = new V(0, 0, 1).applyQuaternion(d.q), front = [.7, 1.0, 1.25].every(k => nav.free(d.p.clone().setY(0).addScaledVector(fz, k), .45));
  const VA = A.vault; return { towardDoor, lateral, inside, path: !!path && path.length > 0, w: +v.ud.w, d: +v.ud.d, h: +v.ud.h, front,
    vok: !!VA?.ok, fb: VA?.fb, clipped: VA?.clipped?.length || 0, shell: !!VA?.room?.getObjectByName?.('shell') };
});
// Weg Büro → Geheimtür → Raummitte mit offener Tür: Spieler läuft wirklich (Kollision von Türblatt und Einbauten)
const vw = await page.evaluate(async () => {
  const A = __cc, S = A.world.spots, V = A.camera.position.constructor, VA = A.vault; if (!VA?.ok) return { none: true };
  const d = S.spot_vault_door, v = S.spot_vault, fz = new V(0, 0, 1).applyQuaternion(d.q);
  VA.setOpen(true); for (let i = 0; i < 60 && !VA.doorOpen(); i++) await new Promise(r => setTimeout(r, 100));
  await new Promise(r => setTimeout(r, 1800));   // Türblatt ganz offen
  const start = d.p.clone().setY(0).addScaledVector(fz, 1.6), pts = [d.p.clone().setY(0).addScaledVector(fz, .6), d.p.clone().setY(0).addScaledVector(fz, -.7), v.p.clone().setY(0)];
  A.player.spawn(start, Math.atan2(fz.x, fz.z)); await new Promise(r => setTimeout(r, 200));
  const t0 = performance.now();
  for (const q of pts) while (performance.now() - t0 < 14000) { const p = A.player.pos, dx = q.x - p.x, dz = q.z - p.z; if (Math.hypot(dx, dz) < .3) break; A.player.yaw = Math.atan2(-dx, -dz); A.player.keys.KeyW = true; await new Promise(r => setTimeout(r, 40)); }
  A.player.keys.KeyW = false; await new Promise(r => setTimeout(r, 200));
  const end = A.player.pos.clone().setY(0), inRoom = VA.inRoom(end), dc = end.distanceTo(v.p.clone().setY(0)), nv = A.staff.nav.path(start, v.p.clone());
  VA.setOpen(false); A.player.spawn(new V(0, 0, 0), 0);
  return { open: true, inRoom, dc, nav: !!nv };
});
ok(vt.towardDoor > .99 && vt.lateral < vt.w / 2 - .5, `spot_vault: +z zeigt zur Wand mit der Geheimtür (Öffnung ${vt.lateral.toFixed(2)} m neben der Mitte)`);
ok(vt.w >= 3.99 && vt.d >= 2.99 && vt.h >= 2.6, `Geheimraum lichte ${vt.w.toFixed(2)} (entlang der Türwand) × ${vt.d.toFixed(2)} m, Höhe ${vt.h.toFixed(2)} m (vault.glb: 4,0 × 3,0 × 2,6)`);
ok(vt.inside && vt.path, 'Geheimraum vom Büro aus begehbar (Weg durch die Öffnung)');
ok(vt.front, 'vor der Geheimtür im Büro 1,2 m frei (kein Tresor, Tisch, Stuhl, Regal)');
ok(vt.vok && vt.fb === false && !vt.clipped && !vt.shell, `vault.js nutzt die Hallen-Marken (kein Ersatzplatz, keine eigene Hülle, kein Clipping: fb ${vt.fb}, clipped ${vt.clipped}, shell ${vt.shell})`);
ok(!vw.none && vw.inRoom && vw.dc < .6 && vw.nav, `Weg Büro → Geheimtür → Raummitte bei offener Tür (Spieler läuft, Abstand zur Mitte ${vw.dc?.toFixed(2)} m, Wegenetz ${vw.nav})`);
const dr = await page.evaluate(async () => {
  const A = __cc, S = A.world.spots, V = A.camera.position.constructor, D = A.hallDoor;
  if (!D?.D) return { none: true };
  const f = new V(0, 0, 1).applyQuaternion(S.spot_door_yard.q), mid = S.spot_door_yard.p.clone();
  A.player.spawn(mid.clone().addScaledVector(f, -1.5).setY(0), -Math.PI / 2);   // Spieler innen 1,5 m vor der Tür
  let open = D.state(); for (let i = 0; i < 40 && !open.open; i++) { await new Promise(r => setTimeout(r, 100)); open = D.state(); }
  A.player.spawn(new V(0, 0, 0), 0); let shut = D.state(); for (let i = 0; i < 100 && shut.ang > 0; i++) { await new Promise(r => setTimeout(r, 100)); shut = D.state(); }   // Schließer: bis 10 s (unter Last langsamer)
  const nav = A.staff.nav, path = nav.path(mid.clone().addScaledVector(f, -1.1), mid.clone().addScaledVector(f, 2.0));
  return { open: open.open, shut: !shut.open, locked: open.locked, out: f.x, path: !!path };
});
ok(!dr.none, 'Hoftür (Teil door_yard) geladen');
ok(dr.out > .95, 'spot_door_yard: +z zeigt nach außen (Hof, +x)');
ok(dr.open && !dr.locked, 'Hoftür öffnet für den Spieler (mit Tor 3)');
ok(dr.shut, 'Hoftür fällt wieder zu');
ok(dr.path, 'Laufweg innen ↔ Hof durch die Tür');

// ---------- 6) Erreichbarkeit aller Standplätze (alle Stationen + Ausbauten) ----------
// Von jedem Standplatz (Pausenstühle/Personal, Füllplätze, Recycling, Leergut, Werkbänke, Vorrichtung, Geheimtür innen/außen,
// Hoftür innen/außen, Müllcontainer, Putzecke, Sicherungskasten, Whiteboard, Katzenkorb/-napf) gibt es einen Weg zum Spieler-Start und zum Abladeplatz. Standpunkt: erster freier Punkt
// höchstens 1,0 m vom Platz (vorn, hinten, seitlich, ringsum) – so findet ihn auch staff.js; Sitzplätze dürfen nicht in einer Tasche liegen.
await openVault(true);
const rc = await page.evaluate(() => {
  const A = __cc, nav = A.staff.nav, S = A.world.spots, V = A.camera.position.constructor;
  const names = Object.keys(S).filter(n => /^spot_staff_\d+$/.test(n)).concat(['spot_fill_w', 'spot_fill_a', 'spot_recycle', 'spot_returns', 'spot_bench_1', 'spot_bench_2', 'spot_jig', 'spot_dumpster', 'spot_sink', 'spot_fusebox', 'spot_whiteboard', 'spot_catbed', 'spot_catbowl']);
  const start = S.spot_spawn.p.clone().setY(0), pc = S.spot_pad.p, pr = +(S.spot_pad.ud?.r || 2.5);
  // Abladeplatz: Mitte liegt unter dem Schacht (Ware-Haufen); Ziel ist ein freier Punkt auf der Abladefläche, der vom Spieler-Start aus erreichbar ist
  let pad = null; for (let d = 0; d <= pr && !pad; d += .25) for (let k = 0; k < 16 && !pad; k++) { const q = new V(pc.x + Math.cos(k / 8 * Math.PI) * d, 0, pc.z + Math.sin(k / 8 * Math.PI) * d); if (nav.free(q, .26) && nav.path(start, q)) pad = q; }
  if (!pad) return { n: 0, bad: ['Abladefläche selbst nicht erreichbar'], seen: [] };
  const T = { start, pad };
  const pts = names.filter(n => S[n]).map(n => ({ n, p: S[n].p.clone().setY(0), q: S[n].q }));
  const side = (n, s) => { const f = new V(0, 0, 1).applyQuaternion(S[n].q).setY(0).normalize(); return S[n].p.clone().setY(0).addScaledVector(f, s); };
  pts.push({ n: 'spot_vault (innen)', p: S.spot_vault.p.clone().setY(0) }, { n: 'spot_vault_door (Büro)', p: side('spot_vault_door', .7) }, { n: 'spot_vault_door (Raum)', p: side('spot_vault_door', -.7) },
    { n: 'spot_door_yard (innen)', p: side('spot_door_yard', -.9) }, { n: 'spot_door_yard (Hof)', p: side('spot_door_yard', .9) });
  const bad = [], seen = [];
  for (const P of pts) {
    const dirs = P.q ? [0, Math.PI, Math.PI / 2, -Math.PI / 2].map(a => new V(Math.sin(a), 0, Math.cos(a)).applyQuaternion(P.q).setY(0).normalize()) : [];
    const cand = []; for (const d of dirs) { const q = nav.approach(P.p, d, .3, 1.0); if (q) cand.push(q); }
    const nf = nav.nearFree(P.p, .26, 1.0); if (nf) cand.push(nf);
    let hit = null; for (const c of cand) { const a = nav.path(c, T.start), b = nav.path(c, T.pad); if (a && b) { hit = c; break; } }
    if (!cand.length) bad.push(P.n + ' (kein freier Standpunkt)'); else if (!hit) bad.push(P.n + ' (kein Weg hinaus)'); else seen.push(P.n);
  }
  return { n: pts.length, bad, seen };
});
await openVault(false);
ok(rc.n >= 16 && !rc.bad.length, `${rc.n} Standplätze erreichbar (Weg zum Spieler-Start und zum Abladeplatz)` + (rc.bad.length ? ' – ' + rc.bad.join('; ') : ''));

// Draufsichten (ohne Dach)
await page.evaluate(() => { __cc.pause(true); __cc.scene.updateMatrixWorld(true); __cc.scene.traverse(o => { if (!o.isMesh || !o.geometry) return; if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld); if (bb.min.y > 4.8) o.visible = false; }); });
for (const [n, eye, at] of [['layout-h1', [0, 34, .1], [0, 0, 0]], ['layout-h2', [-26, 30, .1], [-26, 0, 0]]]) {
  await page.evaluate(([e, a]) => { const c = __cc.camera; c.position.set(...e); c.lookAt(...a); c.updateMatrixWorld(true); }, [eye, at]);
  await W(500); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
}
await browser.close(); srv.close();
console.log(fails ? `LAYOUT: ${fails} Fehler` : 'LAYOUT OK');
process.exit(fails ? 1 : 0);
