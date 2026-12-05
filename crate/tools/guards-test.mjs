// Wachleute als Figuren (guards.js, EMPIRE.md Phase 3): ohne Wachhaus keine Figuren, mit 2 eingestellten Wachleuten 2 Figuren aus people.glb,
// tagsüber am Posten (spot_guard_post), nachts auf Streife (Hof, mit Grundstück Süd auch dort) ohne in Kollidern zu stecken oder durch Wände/
// Zäune zu laufen, nie in den Hallen; Einbruch → Wachleute laufen hin, schießen (EMP_GUARDS) und die Einbrecher nehmen Schaden;
// E am Wachmann (Hinweis + Satz); alter Spielstand ohne Imperium lädt; keine Seitenfehler.
//   node crate/tools/guards-test.mjs [ausgabeordner]   → endet mit GUARDS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-guards'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(1, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
const st = () => E(() => __cc.guards.state());
// Spieler an (x, z), Blick auf (tx, ty, tz)
const look = (p, t) => E(([p, t]) => { const A = __cc, V = A.camera.position.constructor, dx = t[0] - p[0], dz = t[2] - p[2];
  A.player.spawn(new V(p[0], 0, p[2]), Math.atan2(-dx, -dz)); A.player.pitch = Math.atan2(t[1] - 1.6, Math.hypot(dx, dz)); }, [p, t]);
// Spielzeit auf eine Uhrzeit stellen (vorwärts)
const hour = h => E(async h => { const { hourAt } = await import('./js/data.js'); const S = __cc.eco.S; let t = S.time; for (let i = 0; i < 4000 && !(hourAt(t) >= h && hourAt(t) < h + .5); i++) t += 3; S.time = t; return hourAt(t); }, h);
const waitFor = async (f, ms = 8000) => { const t0 = Date.now(); let r; while (Date.now() - t0 < ms) { r = await f(); if (r) return r; await W(150); } return r; };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e7; A.eco.S.xp = 1e6; A.eco.S.time = 2000;
  A.eco.S.offers = A.eco.S.offers.filter(c => !c.tutorial); A.burglars.tonight = () => false; });   // kein Zufalls-Einbruch während der Streife
await W(400);

// 1) ohne Wachhaus: keine Figuren (auch wenn im Zustand Wachleute stehen)
let s = await E(() => { const A = __cc; A.empire.S.guards = 2; return null; }); await W(500); s = await st();
ok(s.want === 0 && s.n === 0, 'ohne Wachhaus keine Wachleute ' + JSON.stringify({ want: s.want, n: s.n }));
await E(() => { __cc.empire.S.guards = 0; });
// 2) Wachhaus + 2 Wachleute einstellen
let r = await E(() => { const A = __cc; const u = A.buyUpgrade('guardhouse'); const a = A.empAct('guard', '', '1'), b = A.empAct('guard', '', '1'); return { u: u.ok, a: a.ok, b: b.ok, n: A.empire.S.guards }; });
await W(600); s = await st();
ok(r.u && r.a && r.b && r.n === 2 && s.n === 2 && s.list.every(g => g.model), 'Wachhaus + 2 Wachleute → 2 Figuren aus people.glb ' + JSON.stringify({ r, n: s.n, roles: s.list.map(g => g.role) }));
ok(s.spots.post && s.route.length >= 4, 'Posten und Streifenpunkte im Hof ' + JSON.stringify({ post: s.spots.post, route: s.route }));

// 3) Tag: einer am Posten
let h = await hour(10); await E(() => { __cc.timeScale = 3; });
s = await waitFor(async () => { const x = await st(); const g = x.list.find(g => g.i === 0); return g && g.at && !g.moving && Math.hypot(g.p[0] - x.spots.post[0], g.p[1] - x.spots.post[1]) < .6 ? x : null; }, 20000) || await st();
await E(() => { __cc.timeScale = 1; });
const g0 = s.list.find(g => g.i === 0);
ok(!s.night && g0 && g0.mode === 'day' && Math.hypot(g0.p[0] - s.spots.post[0], g0.p[1] - s.spots.post[1]) < .6, `Tag (${h.toFixed(1)} Uhr): Wachmann 1 steht am Posten ` + JSON.stringify(g0));
const g1 = s.list.find(g => g.i === 1); ok(g1 && g1.goal && g1.goal !== 'post' && g1.mode === 'day', 'Tag: Wachmann 2 an seinem Platz im Hof ' + JSON.stringify(g1));
await look([s.spots.post[0] - 4.2, 0, s.spots.post[1] + 2.6], [s.spots.post[0], 1.2, s.spots.post[1]]); await W(900); await snap('01-tag-posten');

// Ansprechen (E)
r = await E(() => { const A = __cc, g = A.guards.list.find(g => g.i === 0), V = A.camera.position.constructor, p = g.w.pos;
  A.player.spawn(new V(p.x - 1.6, 0, p.z), Math.atan2(-1.6, 0)); A.player.pitch = -.2; A.interact.aim(); const P = A.interact.prompt();
  let toast = null; const t0 = A.ui.toast; A.ui.toast = (x, k) => { toast = x; return t0.call(A.ui, x, k); }; A.interact.aim(); A.interact.use(); A.ui.toast = t0;
  return { title: P.title, keys: P.keys.map(k => k.join(':')), toast }; });
ok(/Wach|Guard/.test(r.title || '') && r.keys.some(k => k.startsWith('E:')) && /Brandt/.test(r.toast || ''), 'E am Wachmann: Hinweis + Satz ' + JSON.stringify(r));
await W(400); await snap('02-ansprechen');

// 4) Nacht: Streife, nie in Kollidern/Hallen, nie durch Wände
// Live-Prüfung (alle 80 ms, gegen die Welt in genau diesem Moment – Tore/Türen bewegen sich, Lieferwagen parken):
// in Kollision (feste Welt, Lkw; Tor-/Türblätter mit Lage jetzt), Schritt durch eine Wand (Strahl alter → neuer Punkt), in der Halle
const track = (inHallOk = false) => E(inHallOk => { const A = __cc, V = A.camera.position.constructor, M = ((0xffff) << 16) | 1 | 16, last = new Map();
  const T = window.__tr = { n: 0, moved: 0, stuck: 0, wall: 0, hall: 0, worst: '', goals: {} };
  const own = (x, z) => { const o = []; A.phys.world.intersectionsWithShape({ x, y: .95, z }, { x: 0, y: 0, z: 0, w: 1 }, new A.phys.R.Cuboid(.18, .7, .18), c => { const w = A.phys.owner.get(c.handle);
    if (c.parent()?.isFixed?.() === false && w?.type !== 'truck' && w?.type !== 'vehicle') return true; o.push(w ? w.type : 'static'); return true; }, undefined, M); return o; };
  window.__ti = setInterval(() => { for (const g of A.guards.list) { const x = g.w.pos.x, z = g.w.pos.z;
    if (g.mode === 'night' && g.goalName) (T.goals[g.i] ||= []).includes(g.goalName) || T.goals[g.i].push(g.goalName);
    if (!inHallOk && x > -36.5 && x < 16.2 && z > -12.2 && z < 10.8) T.hall++;
    const o = g.st === 'hurt' ? [] : own(x, z); if (o.length) { T.stuck++; T.worst = `in ${o.join('+')} bei ${x.toFixed(2)},${z.toFixed(2)}`; }
    const p = last.get(g.i); last.set(g.i, [x, z]); if (!p) continue; const d = Math.hypot(x - p[0], z - p[1]); if (d < 1e-3) continue; T.n++; T.moved += d;
    const h = A.phys.ray(new V(p[0], 1, p[1]), new V(x - p[0], 0, z - p[1]).normalize(), d, M); if (h && h.toi < d - .02) { T.wall++; T.worst = `durch ${h.owner?.type || 'static'} ${p.map(v => v.toFixed(2))} → ${x.toFixed(2)},${z.toFixed(2)}`; } } }, 80); }, inHallOk);
const untrack = () => E(() => { clearInterval(window.__ti); const T = window.__tr; T.moved = +T.moved.toFixed(1); return T; });
const patrol = async (tag, secs) => {
  await hour(22);
  await E(() => { const A = __cc; A.player.spawn(new (A.camera.position.constructor)(-6, 0, 0), 0); A.timeScale = 3; }); await track();
  await W(secs * 1000);
  const T = await untrack(); await E(() => { __cc.timeScale = 1; });
  return { ...T, st: await st() };
};
let p1 = await patrol('hof', 14);
ok(p1.st.night && p1.st.list.every(g => g.mode === 'night'), 'Nacht: alle auf Streife');
ok(p1.n > 60 && p1.moved > 15 && Object.values(p1.goals).every(s => s.length >= 2), `Streife läuft über mehrere Punkte (${p1.moved} m) ` + JSON.stringify(p1.goals));
ok(p1.stuck === 0 && p1.wall === 0 && p1.hall === 0, `nie in Kollidern, nie durch Wände, nie in der Halle (${p1.n} Schritte) ` + JSON.stringify({ stuck: p1.stuck, wall: p1.wall, hall: p1.hall, worst: p1.worst }));
await E(() => { const A = __cc, g = A.guards.list[0], V = A.camera.position.constructor; const p = g.w.pos; A.player.spawn(new V(p.x + 4, 0, p.z + 3), Math.atan2(4, 3)); A.player.pitch = -.05; });
await W(900); await snap('03-nacht-streife');

// 5) mit Grundstück Süd: Streife auch dort
r = await E(() => ['lot_south', 'garage3', 'lounge'].map(id => __cc.buyUpgrade(id).ok)); await W(400);
s = await st();
ok(r.every(Boolean) && s.grid?.lot && ['gy', 'gl', 'gar'].every(n => s.route.includes(n)), 'Grundstück Süd: Streifenpunkte am Tor, im Grundstück, an der Garage ' + JSON.stringify(s.route));
let p2 = await patrol('grundstueck', 26);
const inLot = p2.st.list.some(g => g.p[1] > 12.5) || Object.values(p2.goals).some(s => s.some(n => ['gl', 'gar', 'le', 'lw'].includes(n)));
ok(inLot, 'Streife erreicht das Grundstück ' + JSON.stringify(p2.goals));
ok(p2.stuck === 0 && p2.wall === 0 && p2.hall === 0, `Grundstück: nie in Kollidern/durch Wände/in der Halle (${p2.n} Schritte, ${p2.moved} m) ` + JSON.stringify({ stuck: p2.stuck, wall: p2.wall, hall: p2.hall, worst: p2.worst }));
await E(() => { const A = __cc, g = A.guards.list.reduce((a, b) => (b.w.pos.z > a.w.pos.z ? b : a)), V = A.camera.position.constructor, p = g.w.pos; A.player.spawn(new V(p.x + 3.5, 0, p.z - 3), Math.atan2(3.5, -3)); A.player.pitch = -.05; });
await W(900); await snap('04-nacht-grundstueck');

// 6) Einbruch: Wachleute laufen hin, schießen, Einbrecher nehmen Schaden
await E(() => { const A = __cc, V = A.camera.position.constructor; for (let i = 0; i < 6; i++) { const it = A.items.create('w:falcon', []); A.items.free(it, new V(2 + i * .3, .5, 3), new A.camera.quaternion.constructor()); }
  A.player.spawn(new V(-6, 0, 9), 0); A.guards.shots = 0; A.guards.hits = 0; A.burglars.start(2, 2, true); A.timeScale = 2;
  }); await track(true);
r = await waitFor(async () => { const x = await E(() => { const A = __cc, R = A.burglars.R; return { shots: A.guards.shots, hits: A.guards.hits, hp: R ? R.list.map(b => Math.round(b.hp)) : null, down: R?.down ?? -1, end: !R, last: A.burglars.last }; });
  return x.hits > 0 && x.shots > 1 ? x : null; }, 90000) || await E(() => ({ shots: __cc.guards.shots, hits: __cc.guards.hits, st: __cc.guards.state(), raid: __cc.burglars.state().raid }));
const fight = await st();
ok(r.shots > 0 && r.hits > 0, 'Einbruch: Wachleute schießen und treffen ' + JSON.stringify(r));
ok(fight.list.some(g => g.st === 'fight' || g.st === 'hurt') || r.end || (r.down > 0), 'Wachleute im Einsatz ' + JSON.stringify(fight.list.map(g => [g.i, g.st, g.hp, g.gun])));
// Bild: hinter einem schießenden Wachmann, Blick zum Einbrecher
await waitFor(() => E(() => __cc.guards.list.some(g => g.seen)), 15000);
await E(() => { const A = __cc, V = A.camera.position.constructor, g = A.guards.list.find(g => g.seen) || A.guards.list[0], b = g.seen || A.burglars.R?.list.find(b => !b.down && !b.gone);
  const p = g.w.pos, t = b ? b.w.pos : p.clone().add(new V(0, 0, 3)), d = t.clone().sub(p).setY(0).normalize(), c = p.clone().addScaledVector(d, -2.6).add(new V(-d.z * 1.1, 0, d.x * 1.1));
  A.player.spawn(new V(c.x, 0, c.z), Math.atan2(-(t.x - c.x), -(t.z - c.z))); A.player.pitch = -.08; A.timeScale = .5; });
await W(700); await snap('05-einbruch'); await E(() => { __cc.timeScale = 2; });
r = await waitFor(async () => { const x = await E(() => !__cc.burglars.R); return x || null; }, 120000);
const trail = { ...(await untrack()), ...(await E(() => { const A = __cc, R = A.burglars.R; A.timeScale = 1;
  return { last: A.burglars.last, st: A.guards.state(), raid: R ? { ph: R.phase, t: Math.round(R.t), b: R.list.map(b => [b.st, Math.round(b.hp), !!b.down, !!b.gone, +b.w.pos.x.toFixed(1), +b.w.pos.z.toFixed(1)]) } : null }; })) };
ok(trail.n > 20 && trail.stuck === 0 && trail.wall === 0, `Einsatz: Wachleute laufen nicht durch Wände/stecken nicht fest (${trail.n} Schritte) ${trail.worst}`);
ok(!!trail.last && trail.st.list.every(g => g.st === 'duty'), 'Einbruch vorbei, Wachleute wieder im Dienst (verletzte wieder auf den Beinen) ' + JSON.stringify({ rep: trail.last, raid: trail.raid, g: trail.st.list.map(g => [g.st, g.hp, g.p, g.moving, g.why, g.tgt, g.path]) }));

// 7) Speichern/Laden: alter Spielstand ohne Imperium lädt (keine Wachleute), mit Imperium kommen die Figuren wieder
r = await E(() => { const A = __cc; A.save('3'); const l = A.load('3'); A.ui.play(); A.pause(false); return l; }); await W(800); s = await st();
ok(r && s.n === 2, 'Spielstand mit 2 Wachleuten lädt: 2 Figuren ' + JSON.stringify({ n: s.n }));
r = await E(() => { const A = __cc, k = 'crate.save.3', d = JSON.parse(localStorage.getItem(k)); delete d.eco.emp; localStorage.setItem(k, JSON.stringify(d)); const l = A.load('3'); A.ui.play(); A.pause(false); return l; });
await W(800); s = await st();
ok(r && s.n === 0 && s.want === 0, 'alter Spielstand ohne Imperium lädt: keine Wachleute ' + JSON.stringify({ n: s.n }));
ok(fails === 0, 'keine Seitenfehler'); console.log(fails ? 'GUARDS FAIL' : 'GUARDS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
