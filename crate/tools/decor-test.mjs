// Deko zum Aufstellen (hdecor.js, Laptop „Gestalten“ → Deko): Modelle + Vorschaubilder, Sperren (Stufe, Geld, Bereich, Laufwege), Aufstellen über
// Blick + Geisterbild + Linksklick, Hitbox, Wanduhr mit Spielzeit, Boxsack, Pokale je Erfolg, Banner mit Logo, Verschieben, Verkaufen, Laptop-Karten, Aufwand, Speichern/Laden.
//   node crate/tools/decor-test.mjs   → endet mit DECOR OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 960, height: 540 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text().slice(0, 300)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });


const r = await E(async () => {
  const A = __cc, H = A.hdecor, out = {}, sleep = ms => new Promise(r => setTimeout(r, ms)), THREE = await import('three'), V = THREE.Vector3;
  const { DECOR, DECOR_MAX } = await import('./js/data.js');
  A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.pcTour = 'done'; A.eco.S.tut = 99; await sleep(500);
  out.tpl = Object.keys(DECOR).filter(k => H.has() && H.dims(k).w > 0 && !!H.thumb(k)).length;
  out.thumbs = Object.keys(DECOR).map(k => H.thumb(k).length).filter(n => n > 3000).length;
  // gesperrt: Stufe, Geld, Bereich, Platz, Laufweg
  A.eco.S.xp = 0; out.lvl = H.check('arcade', new V(-13, 0, -5), Math.PI).err;
  A.eco.S.xp = 1e8; A.eco.S.money = 10; out.money = H.check('sofa', new V(-13, 0, -5), Math.PI).err; A.eco.S.money = 1e6;
  out.yard = H.check('plant', new V(30, 0, 0), 0).err;
  out.lab = H.check('plant', new V(-42, 0, 0), 0).err;   // Labor ohne Ausbau
  const N = A.staff.nav.nodes, e0 = N.find(n => n.ok && n.links.size), e1 = N[[...e0.links][0]];
  const mid = e0.p.clone().lerp(e1.p, .5); out.path = H.check('plant', mid, 0).err;
  // freie Stellen suchen (Raster), Sofa aufstellen über den echten Ablauf (Blick → Geisterbild → Linksklick)
  let spot = null; for (let x = -15; x <= 15 && !spot; x += .5) for (let z = -10; z <= 10 && !spot; z += .5) if (H.check('sofa', new V(x, 0, z), 0).ok && H.check('sofa', new V(x, 0, z), Math.PI).ok) spot = [x, z];
  out.spot = spot;
  const links0 = N.reduce((s, n) => s + n.links.size, 0), ver0 = A.staff.nav.version;
  const dz = 2.6; A.player.spawn(new V(spot[0], 0, spot[1] - dz), Math.PI); A.player.pitch = -Math.atan2(1.6, dz); await sleep(300);
  H.begin('sofa'); H.place.ry = Math.PI; await sleep(200);
  out.ghost = { ok: H.place.res.ok, err: H.place.res.err, vis: H.place.ghost.visible, d: H.place.pos ? +Math.hypot(H.place.pos.x - spot[0], H.place.pos.z - spot[1]).toFixed(2) : null };
  if (!H.place.res.ok) { H.cancel(); H.act({ op: 'add', k: 'sofa', x: spot[0], y: 0, z: spot[1], ry: Math.PI }); } else { A.interact._hook('primary'); }
  const m0 = 1e6; await sleep(900);
  const D = A.eco.S.style.decor[0];
  out.placed = { n: A.eco.S.style.decor.length, paid: m0 - A.eco.S.money, built: H.built.size, ver: A.staff.nav.version > ver0, links: N.reduce((s, n) => s + n.links.size, 0) === links0 || A.staff.nav.nodes.reduce((s, n) => s + n.links.size, 0) === links0 };
  const hit = A.phys.ray(new V(D.x, .5, D.z - 2), new V(0, 0, 1), 3); out.hitbox = hit?.owner?.type || null;
  out.again = H.check('plant', new V(D.x, 0, D.z), 0).err;
  // Wandstück: Uhr an der Westwand von Halle 1 (erste Stelle, die passt)
  let wall = null; for (let z = -9; z <= 9 && !wall; z += .5) for (const y of [2.2, 2.8]) if (!wall && H.check('clock', new V(-15.9, y, z), Math.PI / 2).ok) wall = [y, z];
  const rc = H.act({ op: 'add', k: 'clock', x: -15.9, y: wall[0], z: wall[1], ry: Math.PI / 2 }); await sleep(200);
  const CB = [...H.built.values()].find(B => B.D.k === 'clock');
  A.eco.S.time = 0; H.frame(0); const q1 = CB.parts.hand_m.quaternion.clone(); A.eco.S.time += 600; H.frame(0); out.clock = { ok: rc.ok, turns: q1.angleTo(CB.parts.hand_m.quaternion) > .01 };
  out.wallAir = H.check('clock', new V(-10, 2.4, 0), Math.PI / 2).err;
  // Boxsack schwingt nach einem Schlag, steht danach wieder still; Vitrine zeigt je Erfolg einen Pokal; Banner trägt das Logo
  let bs = null; for (let x = -15; x <= 15 && !bs; x += .5) for (let z = -10; z <= 10 && !bs; z += .5) if (H.check('bag', new V(x, 0, z), 0).ok) bs = [x, z];
  const rb = H.act({ op: 'add', k: 'bag', x: bs[0], y: 0, z: bs[1], ry: 0 }); await sleep(100); H.sync(); const BB = [...H.built.values()].find(B => B.D.k === 'bag');
  H.punch.set(BB.D.id, { t: A.time - .4, a: .28, ax: new V(1, 0, 0) }); H.frame(0); const sw = BB.parts.bag.quaternion.angleTo(BB.parts.bag.userData.rest);
  H.punch.set(BB.D.id, { t: A.time - 20, a: .28, ax: new V(1, 0, 0) }); H.frame(0); out.bag = { ok: rb.ok, swing: +sw.toFixed(3), rest: +BB.parts.bag.quaternion.angleTo(BB.parts.bag.userData.rest).toFixed(3) };
  let ts = null; for (let x = -15; x <= 15 && !ts; x += .5) for (let z = -10; z <= 10 && !ts; z += .5) for (const ry of [0, Math.PI / 2, Math.PI, -Math.PI / 2]) if (!ts && H.check('trophy', new V(x, 0, z), ry).ok) ts = [x, z, ry];
  const rt = ts ? H.act({ op: 'add', k: 'trophy', x: ts[0], y: 0, z: ts[1], ry: ts[2] }) : { ok: false }; await sleep(100); H.sync(); H.frame(0);
  const TB = [...H.built.values()].find(B => B.D.k === 'trophy'), ach = A.modules.find(m => m.name === 'ach')?.count() || 0;
  out.trophy = { ok: rt.ok, vis: TB ? Object.keys(TB.parts).filter(k => TB.parts[k].visible).length : -1, ach };
  let bw = null; for (let z = -9; z <= 9 && !bw; z += .5) for (const y of [2.6, 3.2]) if (!bw && H.check('banner', new V(-15.9, y, z), Math.PI / 2).ok) bw = [y, z];
  const rbn = bw ? H.act({ op: 'add', k: 'banner', x: -15.9, y: bw[0], z: bw[1], ry: Math.PI / 2 }) : { ok: false }; await sleep(100); H.sync();
  const BN = [...H.built.values()].find(B => B.D.k === 'banner'); let logo = false; BN?.obj.traverse(o => { if (o.isMesh && o.material.map === A.custom.signs.tex.tall && o.geometry.attributes.uv) logo = true; });
  out.banner = { ok: rbn.ok, logo };
  // Verschieben (E) und Verkaufen (X): Hälfte zurück
  const mv = H.act({ op: 'move', id: D.id, x: D.x, y: 0, z: D.z, ry: 0 }); out.move = mv.ok && A.eco.S.style.decor[0].ry === 0;
  const mB = A.eco.S.money, sl = H.act({ op: 'sell', id: rb.id }); await sleep(100); H.sync();
  out.sell = { ok: sl.ok, back: A.eco.S.money - mB, half: Math.round(DECOR.bag.cost / 2), gone: ![...H.built.values()].some(B => B.D.k === 'bag') };
  // Laptop: Karten mit Vorschaubild
  A.ui.openLaptop(); await sleep(200); A.ui.tab = 'style'; A.ui.renderLaptop(); await sleep(100);
  out.ui = { cards: document.querySelectorAll('.lt-body .sy-dc').length, img: [...document.querySelectorAll('.lt-body .sy-dc img')].filter(i => i.src.startsWith('data:image/png')).length };
  document.querySelector('.lt-body .sy-dc[data-k="plant"]')?.click(); await sleep(200); out.ui.placing = H.place?.k || null; out.ui.closed = A.ui.mode !== 'laptop';
  A.interact._hook('secondary'); out.ui.cancel = !H.place;
  // Aufwand je Bild mit vielen Stücken
  for (let i = 0; i < 16; i++) A.eco.S.style.decor.push({ id: 900 + i, k: ['plant', 'clock', 'arcade', 'vending'][i % 4], x: -30 + i, y: i % 4 === 1 ? 2 : 0, z: 30, ry: 0 });
  H.sync(); let t0 = performance.now(); for (let i = 0; i < 300; i++) H.frame(1 / 60); out.ms = +((performance.now() - t0) / 300).toFixed(3);
  A.eco.S.style.decor = A.eco.S.style.decor.filter(d => d.id < 900); H.sync();
  // Speichern / Neues Spiel / Laden
  const n0 = A.eco.S.style.decor.length; A.save('decqa'); A.newGame(); await sleep(400);
  out.fresh = { n: A.eco.S.style.decor.length, built: H.built.size };
  A.load('decqa'); await sleep(500); H.sync();
  out.loaded = { n: A.eco.S.style.decor.length, n0, built: H.built.size, cols: [...H.built.values()].every(B => B.cols.length > 0 || B.D.k === 'rug') };
  out.log = A.eco.S.log.filter(e => /^style:decor/.test(String(e.why))).length;
  return out;
});
ok(r.tpl === 14 && r.thumbs === 14, `14 Deko-Modelle geladen, Vorschaubilder gerendert (${r.thumbs})`);
ok(r.lvl === 'level' && r.money === 'money' && r.yard === 'area' && r.lab === 'area', `gesperrt: Stufe (${r.lvl}), Geld (${r.money}), Hof (${r.yard}), Labor ohne Ausbau (${r.lab})`);
ok(r.path === 'path', `Laufweg des Personals bleibt frei (${r.path})`);
ok(!!r.spot && r.ghost.vis, `Geisterbild folgt dem Blick (frei: ${r.ghost.ok}${r.ghost.err ? ' ' + r.ghost.err : ''}, ${r.ghost.d} m neben dem Ziel)`);
ok(r.placed.n === 1 && r.placed.paid === 1800 && r.placed.built === 1 && r.placed.ver, `Sofa aufgestellt (bezahlt ${r.placed.paid}, Laufwege neu berechnet)`);
ok(r.hitbox === 'hdecor' && r.again === 'blocked', `Sofa hat eine Hitbox (${r.hitbox}), Platz ist danach belegt (${r.again})`);
ok(r.clock.ok && r.clock.turns && r.wallAir === 'wall', `Wanduhr an der Wand, Zeiger folgen der Spielzeit; ohne Wand: ${r.wallAir}`);
ok(r.bag.ok && r.bag.swing > .05 && r.bag.rest < .02, `Boxsack schwingt nach Schlag (${r.bag.swing} rad) und kommt zur Ruhe (${r.bag.rest})`);
ok(r.trophy.ok && r.trophy.vis === Math.min(12, r.trophy.ach), `Pokalvitrine: ${r.trophy.vis} Pokale bei ${r.trophy.ach} Erfolgen`);
ok(r.banner.ok && r.banner.logo, 'Firmenbanner trägt das Logo');
ok(r.move, 'Verschieben (drehen am selben Platz)');
ok(r.sell.ok && r.sell.back === r.sell.half && r.sell.gone, `Verkaufen: +${r.sell.back} (Hälfte), Stück weg`);
ok(r.ui.cards === 14 && r.ui.img === 14 && r.ui.placing === 'plant' && r.ui.closed && r.ui.cancel, `Laptop: ${r.ui.cards} Karten mit Bild, Klick → Platzieren, Rechtsklick bricht ab`);
ok(r.ms < .25, `Aufwand: ${r.ms} ms je Bild mit 20 Stücken`);
ok(r.fresh.n === 0 && r.fresh.built === 0, 'Neues Spiel: keine Deko');
ok(r.loaded.n === r.loaded.n0 && r.loaded.built === r.loaded.n && r.loaded.cols, `Laden stellt ${r.loaded.n} Stücke mit Hitbox wieder auf`);
ok(r.log >= 4, `Kassenbuch: ${r.log} Deko-Einträge`);
await browser.close(); srv.close();
console.log(fails ? `DECOR FAIL (${fails})` : 'DECOR OK'); process.exit(fails ? 1 : 0);
