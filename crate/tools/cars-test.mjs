// Fahrbare Luxusautos (cars.js, cars.glb; EMPIRE.md Phase 3): ohne Garage/Kauf kein Auto, Stellplätze, Ein-/Aussteigen, Fahren aus der Garage
// über das Grundstück durch das Tor in den Hof und zurück, Wand stoppt, Figur stoppt, Licht nachts, Speichern/Laden (auch alter Stand), Verkauf.
//   node crate/tools/cars-test.mjs [ausgabeordner]   → endet mit CARS OK  (Bilder: work/crate-cars/)

import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || path.join(ROOT, '..', 'work', 'crate-cars')); fs.mkdirSync(out, { recursive: true });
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
const st = () => E(() => __cc.cars.state());
const car = async id => (await st()).cars.find(c => c.id === id);
const waitFor = async (f, ms = 8000) => { const t0 = Date.now(); let r; while (Date.now() - t0 < ms) { r = await f(); if (r) return r; await W(100); } return r; };
const at = (p, yaw = 0, pitch = 0) => E(([p, yaw, pitch]) => { const A = __cc, V = A.camera.position.constructor; A.player.spawn(new V(p[0], 0, p[1]), yaw); A.player.pitch = pitch; }, [p, yaw, pitch]);
const prompt = () => E(() => { const A = __cc; A.interact.aim(); const P = A.interact.prompt(); return { title: P.title, sub: P.sub, keys: P.keys.map(k => k[0] + ':' + k[1]) }; });
const key = code => E(c => { const A = __cc; A.interact.aim(); if (!A.interact._hook('key', c) && c === 'KeyE') A.interact.use(); }, code);
const clearKeys = () => E(() => { const k = __cc.player.keys; for (const c of ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'Space']) k[c] = false; });
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.money = 1e7; A.eco.S.xp = 1e7; A.light.fixed = 13; });
await W(600);
// Fahren im Browser: Wegpunkte anfahren (lenkt auf den Punkt, Tempo ≤ vmax), Ergebnis je Punkt; stuck = ≥ 2,5 s kaum Bewegung
await E(() => {
  window.__drive = async (pts, opt = {}) => {
    const A = __cc, C = A.cars.mine(); if (!C) return { reached: 0, stuck: 'nicht im Auto', maxV: 0 }; const k = A.player.keys, sleep = ms => new Promise(r => setTimeout(r, ms)), ang = d => Math.atan2(Math.sin(d), Math.cos(d));
    const res = { reached: 0, stuck: false, maxV: 0, path: [], backs: 0 }; let last = C.pos.clone(), lastT = performance.now();
    for (const [x, z, r = 1.6, vm = opt.v || 6] of pts) {
      const t0 = performance.now();
      while (performance.now() - t0 < (opt.ms || 14000)) {
        const dx = x - C.pos.x, dz = z - C.pos.z, d = Math.hypot(dx, dz); if (d < r) break;
        const des = Math.atan2(-dx, -dz), df = ang(des - C.yaw);
        k.KeyA = df > .05; k.KeyD = df < -.05; const want = Math.min(vm, 1.5 + d * .9, Math.abs(df) > .6 ? 3.2 : vm);
        k.KeyW = C.v < want; k.KeyS = C.v > want + 1.5;
        res.maxV = Math.max(res.maxV, C.v);
        if (C.pos.distanceTo(last) > .4) { last = C.pos.clone(); lastT = performance.now(); res.path.push([+C.pos.x.toFixed(1), +C.pos.z.toFixed(1)]); }
        else if (performance.now() - lastT > 1800) {   // hängt: wie ein Mensch kurz zurücksetzen (gegengelenkt), höchstens 2× je Punkt
          if ((res.backs = (res.backs || 0) + 1) > 2 * (res.reached + 1)) { res.stuck = [+C.pos.x.toFixed(2), +C.pos.z.toFixed(2), +C.yaw.toFixed(2), x, z]; break; }
          k.KeyW = false; const sa = k.KeyA; k.KeyA = k.KeyD; k.KeyD = sa; k.KeyS = true; await sleep(1100); k.KeyS = false; k.KeyA = k.KeyD = false; await sleep(250);
          last = C.pos.clone(); lastT = performance.now();
        }
        await sleep(30);
      }
      if (res.stuck) break;
      if (Math.hypot(x - C.pos.x, z - C.pos.z) < r) res.reached++; else break;
    }
    k.KeyW = k.KeyA = k.KeyD = false; k.KeyS = true; const t1 = performance.now(); while (Math.abs(C.v) > .1 && performance.now() - t1 < 4000) await sleep(30); k.KeyS = false;
    return res;
  };
});

// 1) Ohne Garage: kein Auto, kein Modell geladen
let s = await st();
ok(!s.cars.length && !s.loaded, 'ohne Garage: keine Autos, cars.glb nicht geladen');
let r = await E(() => __cc.empAct('car', 'coupe'));
ok(!r?.ok, 'Auto kaufen ohne Garage abgelehnt ' + JSON.stringify(r));
r = await E(() => [__cc.buyUpgrade('lot_south'), __cc.buyUpgrade('garage3')].map(x => !!x?.ok));
ok(r.every(Boolean), 'Grundstück Süd + Garage gekauft');
await W(400); s = await st();
ok(!s.cars.length && !s.loaded, 'Garage ohne gekauftes Auto: kein Auto, cars.glb nicht geladen');

// 2) Kaufen → Auto am Stellplatz, Front zum Tor
r = await E(() => [__cc.empAct('car', 'coupe'), __cc.empAct('car', 'hyper'), __cc.empAct('car', 'muscle')].map(x => !!x?.ok));
ok(r.every(Boolean), 'Vantage GT + Stiletto X + Bulldog 770 gekauft');
s = await waitFor(async () => { const x = await st(); return x.cars.length === 3 ? x : null; }, 30000) || await st();
ok(s.loaded && s.cars.length === 3, 'cars.glb nachgeladen, 3 Autos in der Szene ' + JSON.stringify(s.cars.map(c => c.id)));
const spots = await E(() => [0, 1, 2].map(i => { const sp = __cc.estate.carSpot(i); return sp ? [sp.p.x, sp.p.z] : null; }));
const doors = await E(() => __cc.estate.doors.filter(D => D.kind === 'garage_door').map(D => [D.mid.x, D.mid.z]));
for (const c of s.cars) {
  const sp = spots[c.home];
  ok(sp && Math.hypot(c.p[0] - sp[0], c.p[1] - sp[1]) < .05 && !c.hits, `${c.id} steht auf Stellplatz ${c.home} (${c.p}) frei von Kollision`);
  const f = [-Math.sin(c.yaw), -Math.cos(c.yaw)], d = doors.map(m => [m[0] - c.p[0], m[1] - c.p[1]]).sort((a, b) => Math.hypot(...a) - Math.hypot(...b))[0], dl = Math.hypot(...d);
  ok((f[0] * d[0] + f[1] * d[1]) / dl > .95, `${c.id}: Front zeigt zum Garagentor (yaw ${c.yaw})`);
  ok(c.wheels === 4 && c.brakes === 4 && c.steerW && c.doors.l != null && c.doors.r != null && c.boxes > 4, `${c.id}: Räder, Bremssättel, Lenkrad, Türen, Kollider ` + JSON.stringify({ w: c.wheels, b: c.brakes, d: c.doors, n: c.boxes }));
}
// Spieler läuft nicht durch ein Auto (kinematischer Körper)
r = await E(() => { const A = __cc, C = A.cars.by.coupe, V = A.camera.position.constructor; const h = A.phys.inBox({ x: C.pos.x, y: .8, z: C.pos.z }, { x: .3, y: .3, z: .3 }, { x: 0, y: 0, z: 0, w: 1 }, 0xffffffff); return h.some(o => o.type === 'car'); });
ok(r, 'Auto hat einen Kollisionskörper (owner car)');
// Aufbau: Karosserie längs zur Fahrtrichtung, Räder an den vier Ecken unter der Karosserie, Unterkante über dem Boden
const geo = () => E(() => {
  const A = __cc, T = A.camera.position.constructor;
  return A.cars.list.map(C => {
    C.obj.updateMatrixWorld(true); const inv = C.obj.matrixWorld.clone().invert(); let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9];
    C.bodyG.traverse(m => { if (!m.isMesh) return; m.geometry.computeBoundingBox(); const g = m.geometry.boundingBox;
      for (const x of [g.min.x, g.max.x]) for (const y of [g.min.y, g.max.y]) for (const z of [g.min.z, g.max.z]) { const v = new T(x, y, z).applyMatrix4(m.matrixWorld).applyMatrix4(inv); mn = mn.map((a, i) => Math.min(a, v.getComponent(i))); mx = mx.map((a, i) => Math.max(a, v.getComponent(i))); } });
    const wl = C.wheels.map(w => w.g.getWorldPosition(new T()).applyMatrix4(inv)).map(v => [+v.x.toFixed(3), +v.y.toFixed(3), +v.z.toFixed(3)]);
    // Umriss in Welt (Ecken der Karosserie am Boden)
    const corners = [[mn[0], mn[2]], [mx[0], mn[2]], [mx[0], mx[2]], [mn[0], mx[2]]].map(([x, z]) => new T(x, 0, z).applyMatrix4(C.obj.matrixWorld)).map(v => [v.x, v.z]);
    return { id: C.id, mn: mn.map(v => +v.toFixed(3)), mx: mx.map(v => +v.toFixed(3)), wl, corners, p: [C.pos.x, C.pos.z], home: C.home };
  });
});
let G0 = await geo();
for (const g of G0) {
  const lx = g.mx[0] - g.mn[0], lz = g.mx[2] - g.mn[2], cx = (g.mx[0] + g.mn[0]) / 2, cz = (g.mx[2] + g.mn[2]) / 2;
  ok(lz > lx * 1.6, `${g.id}: Karosserie längs zur Fahrtrichtung (Länge ${lz.toFixed(2)} m entlang vorn/hinten, Breite ${lx.toFixed(2)} m)`);
  const quad = new Set(g.wl.map(w => (w[0] > cx ? 'r' : 'l') + (w[2] > cz ? 'h' : 'v')));
  const inside = g.wl.every(w => w[0] > g.mn[0] && w[0] < g.mx[0] && w[2] > g.mn[2] && w[2] < g.mx[2]);
  const corner = g.wl.every(w => Math.abs(w[0] - cx) > lx * .25 && Math.abs(w[2] - cz) > lz * .25);
  ok(quad.size === 4 && inside && corner, `${g.id}: Räder an den vier Ecken innerhalb der Grundfläche ` + JSON.stringify(g.wl));
  const wy = Math.max(...g.wl.map(w => w[1]));
  ok(g.mn[1] > 0 && g.mn[1] < wy + .3, `${g.id}: Unterkante ${g.mn[1]} über 0 und unter Radmitte + 0,3 (${(wy + .3).toFixed(2)})`);
}
// geparkt: keine Überschneidung, jedes Auto in seiner Bucht
const sat = (a, b) => { for (const P of [a, b]) for (let i = 0; i < 4; i++) { const p0 = P[i], p1 = P[(i + 1) % 4], nx = p1[1] - p0[1], nz = p0[0] - p1[0]; const pr = Q => Q.map(q => q[0] * nx + q[1] * nz); const A1 = pr(a), B1 = pr(b); if (Math.max(...A1) < Math.min(...B1) || Math.max(...B1) < Math.min(...A1)) return false; } return true; };
let olap = []; for (let i = 0; i < G0.length; i++) for (let j = i + 1; j < G0.length; j++) if (sat(G0[i].corners, G0[j].corners)) olap.push(G0[i].id + '/' + G0[j].id);
ok(!olap.length, 'geparkte Autos überschneiden sich nicht ' + JSON.stringify(olap));
const bayW = spots[1] && spots[0] ? Math.abs(spots[1][0] - spots[0][0]) : 3.9;
for (const g of G0) { const sp = spots[g.home]; ok(sp && g.corners.every(c => Math.abs(c[0] - sp[0]) < bayW / 2 && c[1] > 27.2), `${g.id}: liegt in Bucht ${g.home} (x ${sp?.[0].toFixed(2)} ± ${(bayW / 2).toFixed(2)}, hinter dem Tor)`); }
await at([11.6, 35.0], .05, -.3); await W(1500);
await snap('01-garage');
await at([spots[2][0] + .3, 24.8], Math.PI * 1.08, -.12); await W(2500);
await snap('01b-garage-tor');

// 3) Einsteigen
const ex = await E(() => { const A = __cc, C = A.cars.by.coupe, p = new (A.camera.position.constructor)(C.exitL.x, 0, C.exitL.z).applyQuaternion(C.bodyM.quaternion).applyAxisAngle(new (A.camera.position.constructor)(0, 1, 0), C.yaw).add(C.pos); return [p.x, p.z, C.pos.x, C.pos.z]; });
await at([ex[0], ex[1]], Math.atan2(-(ex[2] - ex[0]), -(ex[3] - ex[1])), -.25); await W(300);
let P = await prompt();
ok(P.title === 'Vantage GT' && P.keys.some(k => k.startsWith('E:')), 'Hinweis am Auto: ' + JSON.stringify(P));
await key('KeyE'); await W(200);
s = await st(); let c = s.cars.find(x => x.id === 'coupe');
ok(c.by === 0 && s.mine === 'coupe' && (c.doors.l > 0 || c.doors.r > 0), 'E: eingestiegen, Fahrertür geht auf ' + JSON.stringify(c.doors));
c = await waitFor(async () => { const x = await car('coupe'); return x.engine >= 1 && x.doors.l === 0 ? x : null; }, 5000) || await car('coupe');
ok(c.engine >= 1 && c.doors.l === 0, 'Tür wieder zu, Motor läuft (Anlasser) ' + JSON.stringify({ e: c.engine, d: c.doors }));
s = await st(); ok(s.hud && s.cam === 'ego', 'Tacho sichtbar, Cockpit-Kamera');
r = await E(() => { const A = __cc, C = A.cars.by.coupe, e = C.bodyM.localToWorld(C.eye.clone()); return [A.camera.position.distanceTo(e), A.player.ride != null, A.phys.pCol.isEnabled()]; });
ok(r[0] < .2 && r[1] && !r[2], 'Kamera am Augpunkt m_eye, Spielerkörper aus ' + JSON.stringify(r));
P = await prompt(); r = await E(() => document.querySelector('#carHud .ch-keys')?.textContent || '');
ok(!P.title && !P.keys.length && /W\/S/.test(r) && /H/.test(r) && /V/.test(r), 'Tastenhinweise klein im Tacho, Bildmitte frei ' + JSON.stringify({ P, hud: r }));
r = await E(() => { const A = __cc, C = A.cars.by.coupe, T = A.camera.position.constructor, inv = C.obj.matrixWorld.clone().invert(), cam = A.camera.position.clone().applyMatrix4(inv);
  let mn = [1e9, 1e9, 1e9], mx = [-1e9, -1e9, -1e9]; C.bodyG.traverse(m => { if (!m.isMesh) return; m.geometry.computeBoundingBox(); const g = m.geometry.boundingBox; for (const x of [g.min.x, g.max.x]) for (const y of [g.min.y, g.max.y]) for (const z of [g.min.z, g.max.z]) { const v = new T(x, y, z).applyMatrix4(m.matrixWorld).applyMatrix4(inv); mn = mn.map((a, i) => Math.min(a, v.getComponent(i))); mx = mx.map((a, i) => Math.max(a, v.getComponent(i))); } });
  const inB = [0, 1, 2].every(i => cam.getComponent(i) > mn[i] && cam.getComponent(i) < mx[i]); const eye = C.bodyM.localToWorld(C.eye.clone());
  return [inB, +A.camera.position.distanceTo(eye).toFixed(3), cam.toArray().map(v => +v.toFixed(2)), mn.map(v => +v.toFixed(2)), mx.map(v => +v.toFixed(2))]; });
ok(r[0] && r[1] < .05, 'Cockpit-Kamera innerhalb der Karosserie, an m_eye ' + JSON.stringify(r));
await snap('02-cockpit');
await E(() => { __cc.player.keys.KeyA = true; }); await W(700);
c = await car('coupe'); r = await E(() => { const C = __cc.cars.by.coupe; return [C.steerW.g.quaternion.angleTo(C.steerW.rest), C.wheels.filter(w => w.steer).map(w => +w.d.toFixed(3))]; });
ok(c.steer > .3 && r[0] > 1 && r[1].every(d => d > .3), 'A lenkt: Vorderräder (Ackermann) + Lenkrad drehen ' + JSON.stringify({ steer: c.steer, wheel: r[0].toFixed(2), d: r[1] }));
await snap('02b-cockpit-lenken');
await clearKeys(); await W(900);

// 4) Fahren: aus der Garage, über das Grundstück, durch das Tor in den Hof und zurück
const gate = await E(() => { const D = __cc.estate.doors.find(D => D.kind === 'lot_gate' || D.name === 'lot_gate'); return D ? [D.mid.x, D.mid.z] : null; });
const gz = gate ? gate[1] : 15.8;
const out1 = await E(([gz]) => __drive([[5.7, 24, 1.2, 4], [5.2, 19.8, 1.6, 4], [9, gz, 1.4, 4], [13, gz, 1.2, 4], [17, gz, 1.4, 4], [24, gz, 1.6, 6]]), [gz]);
ok(out1.reached === 6 && !out1.stuck, 'Garage → Grundstück → Tor → Hof ' + JSON.stringify({ reached: out1.reached, stuck: out1.stuck, zurück: out1.backs, maxV: out1.maxV.toFixed(1) }));
r = await E(() => { const A = __cc; return [A.estate.doors.filter(D => D.kind === 'garage_door').map(D => +D.v.toFixed(2)), +A.estate.doors.find(D => D.kind === 'lot_gate' || D.name === 'lot_gate')?.v.toFixed(2)]; });
console.log('  Türen nach der Fahrt: ' + JSON.stringify(r));
c = await car('coupe'); ok(c.p[0] > 17 && !c.hits, 'Auto im Hof ' + c.p);
// Verfolgerkamera
await key('KeyV'); await W(500); s = await st();
r = await E(() => { const A = __cc, C = A.cars.by.coupe; return [A.camera.position.distanceTo(C.pos), A.camera.position.y]; });
ok(s.cam === 'chase' && r[0] > 3 && r[1] > .8, 'V: Verfolgerkamera hinter dem Auto ' + JSON.stringify(r));
// Vollgas-Strecke im Hof (Gänge, Tempo)
const out2 = await E(() => __drive([[30, 9, 2, 9], [35, -2, 2, 13], [33, -11, 2, 8], [27, -3, 2, 8], [27, 9, 2, 7], [20, 15.8, 1.6, 5]], { ms: 16000 }));
ok(out2.reached === 6 && !out2.stuck && out2.maxV > 8, 'Runde im Hof mit Tempo ' + JSON.stringify({ reached: out2.reached, stuck: out2.stuck, zurück: out2.backs, maxV: out2.maxV.toFixed(1) }));
await snap('03-verfolger-hof');
const out3 = await E(([gz]) => __drive([[12, gz, 1.6, 5], [6.5, 21, 1.6, 4], [5.7, 27.5, 1.2, 3], [5.7, 30.2, .7, 2]]), [gz]);
ok(out3.reached === 4 && !out3.stuck, 'zurück durchs Tor in die Garage ' + JSON.stringify({ reached: out3.reached, stuck: out3.stuck, zurück: out3.backs }));
c = await car('coupe'); ok(!c.hits && c.p[1] > 28, 'Auto wieder in der Garage, keine Überschneidung ' + c.p);
// Rückwärts raus (Rückfahrlicht)
await E(() => { __cc.player.keys.KeyS = true; }); await W(500);
c = await car('coupe'); ok(c.gear === 'R' && c.rev > 0 && c.lRev > 0, 'S im Stand: Rückwärtsgang, Rückfahrlicht ' + JSON.stringify({ g: c.gear, rev: c.rev, l: c.lRev }));
await W(900); await clearKeys(); await W(800);

// 5) Wand stoppt: im Grundstück frontal auf die Hallen-Südwand zu
r = await E(() => { const A = __cc, C = A.cars.mine(), V = A.camera.position.constructor; C.pos.set(-4, 0, 21); C.yaw = 0; C.v = 0; A.cars._apply(C, true); return true; }); await W(300);
let hits = 0; await E(() => { window.__hits = 0; __cc.on((n) => { if (n === 'carHit') window.__hits++; }); });
await E(() => { __cc.player.keys.KeyW = true; }); await W(3200); await clearKeys(); await W(1500);
c = await car('coupe'); hits = await E(() => window.__hits);
ok(c.p[1] > 12.4 + c.hl - .3 && Math.abs(c.v) < .2 && !c.hits, 'Wand hält das Auto auf (z ' + c.p[1] + ', Aufprall-Ereignisse ' + hits + ')');
ok(hits >= 1, 'Aufprall erkannt (Klang + Wackeln)');

// 6) Figur voraus stoppt das Auto
r = await E(async () => {
  const A = __cc, C = A.cars.mine(), V = A.camera.position.constructor, PP = await import('/js/people.js');
  C.pos.set(-12, 0, 24); C.yaw = -Math.PI / 2; C.v = 0; A.cars._apply(C, true);   // Front nach +x
  const w = PP.makePerson(A, 'cust_1'); PP.placePerson(A, w, new V(-2, 0, 24), Math.PI / 2); window.__fig = w;
  return [w.pos.x, w.pos.z];
});
await W(200); await E(() => { __cc.player.keys.KeyW = true; }); await W(4500);
c = await car('coupe'); r = await E(() => { const A = __cc, C = A.cars.mine(), w = window.__fig; return [w.pos.x, w.pos.z, C.pos.x + (C.hl - C.cz), C.block]; });
ok(r[2] < r[0] - .3 && Math.abs(r[0] + 2) < .01, 'Figur voraus: Auto hält davor (Front ' + r[2].toFixed(2) + ' < Figur ' + r[0] + ', Grund ' + r[3] + ')');
await clearKeys(); await W(300);
await E(async () => { const PP = await import('/js/people.js'); PP.removePerson(window.__fig); });

// 7) Nacht: Scheinwerfer, Rücklicht
await E(() => { const A = __cc; A.light.fixed = 23; }); await W(1200);
await E(() => { const A = __cc, C = A.cars.mine(); C.pos.set(-20, 0, 22.5); C.yaw = 0; A.cars._apply(C, true); A.cars.camMode = 'chase'; C.chase = null; A.player.yaw = C.yaw + .5; A.player.pitch = -.1; }); await W(1200);
c = await car('coupe'); s = await st();
ok(c.lights === 1 && s.spot.on && c.head > 4 && c.tail > 1, 'nachts: Licht automatisch an (Scheinwerfer-Spot, Rücklicht) ' + JSON.stringify({ l: c.lights, head: c.head, tail: c.tail, spot: s.spot }));
await E(() => { __cc.player.keys.Space = true; }); await W(300);
c = await car('coupe'); ok(c.tail > 4 && c.lBrake > 0, 'Handbremse/Bremse: Bremslicht heller ' + JSON.stringify({ tail: c.tail, l: c.lBrake }));
await snap('04-nacht-licht');
await E(() => { const A = __cc; A.cars.camMode = 'ego'; }); await clearKeys(); await W(300);
await E(() => { __cc.light.fixed = 13; }); await W(800);

// 8) Aussteigen + Parkposition speichern/laden
await E(() => { const A = __cc, C = A.cars.mine(); C.pos.set(-2, 0, 26); C.yaw = .4; C.v = 0; A.cars._apply(C, true); }); await W(400);
await key('KeyE'); await W(400);
s = await st(); c = s.cars.find(x => x.id === 'coupe');
r = await E(() => { const A = __cc; return [A.player.ride == null, A.phys.pCol.isEnabled(), A.player.pos.x, A.player.pos.z]; });
ok(c.by == null && !s.mine && r[0] && r[1] && !s.hud, 'E: ausgestiegen (Körper an, Tacho weg) bei ' + r.slice(2).map(v => v.toFixed(2)));
const parked = c.p.slice(), pyaw = c.yaw;
r = await E(() => { const A = __cc; A.save('3'); const d = JSON.parse(localStorage.getItem('crate.save.3')); return d.mods?.cars; });
ok(r?.p?.coupe && Math.abs(r.p.coupe[0] - parked[0]) < .01, 'Spielstand enthält die Parkposition ' + JSON.stringify(r));
await E(() => { const A = __cc, C = A.cars.by.coupe; C.pos.set(9.6, 0, 22); A.cars._apply(C, true); });
await E(() => { const A = __cc; A.load('3'); A.ui.play(); A.pause(false); });
s = await waitFor(async () => { const x = await st(); return x.cars.length === 3 ? x : null; }, 20000) || await st(); c = s.cars.find(x => x.id === 'coupe');
ok(c && Math.hypot(c.p[0] - parked[0], c.p[1] - parked[1]) < .02 && Math.abs(c.yaw - pyaw) < .001, 'nach Laden: Coupé an der Parkposition ' + JSON.stringify(c?.p));
// alter Spielstand ohne mods.cars → Stellplätze
r = await E(() => { const A = __cc, k = 'crate.save.3', d = JSON.parse(localStorage.getItem(k)); delete d.mods.cars; localStorage.setItem(k, JSON.stringify(d)); const l = A.load('3'); A.ui.play(); A.pause(false); return l; });
s = await waitFor(async () => { const x = await st(); return x.cars.length === 3 ? x : null; }, 20000) || await st();
ok(r && s.cars.every(c => { const sp = spots[c.home]; return sp && Math.hypot(c.p[0] - sp[0], c.p[1] - sp[1]) < .05; }), 'alter Spielstand (ohne Autodaten) lädt: Autos auf den Stellplätzen');

// 8b) Lkw auf fester Strecke: Auto auf der Spur → Lkw hält davor (ohne Überschneidung), hupt, nach Wartezeit abgeschleppt → Lkw fährt weiter
r = await E(() => {
  const A = __cc, T = A.stations.trucks[0], tr = A.eco.S.trucks[0], C = A.cars.by.muscle, V = A.camera.position.constructor; if (!T?.obj || !tr) return { err: 'kein Lkw' };
  const fw = new V(1, 0, 0).applyQuaternion(T.home.q); let at = null;
  for (let d = 13; d < 22 && !at; d += .5) { const p = T.home.p.clone().addScaledVector(fw, d).setY(0), y = Math.atan2(-fw.x, -fw.z); if (!A.cars._hits(C, p, y)) at = { p, y, d }; }
  if (!at) return { err: 'kein freier Platz auf der Spur' };
  C.pos.copy(at.p); C.yaw = at.y; A.cars._apply(C, true); A.cars.towAfter = 6;
  window.__tow = 0; A.on(n => { if (n === 'carTowed') window.__tow++; });
  Object.assign(tr, { status: 'out', t0: A.eco.S.time, dur: 600, delay: 0, ev: null, load: [], dest: 'buyer', stops: [] });
  return { d: at.d, p: [at.p.x, at.p.z] };
});
ok(!r.err, 'Bulldog auf die Lkw-Spur gestellt ' + JSON.stringify(r));
const truckClear = () => E(() => { const A = __cc, T = A.stations.trucks[0], G = A.cars.gates?.truck0, ry = Math.atan2(-new (A.camera.position.constructor)(1, 0, 0).applyQuaternion(T.home.q).z, new (A.camera.position.constructor)(1, 0, 0).applyQuaternion(T.home.q).x);
  return { dShow: +(T.dShow || 0).toFixed(2), hit: !!(G?.dims && A.cars._rectCar(T.obj.position.x, T.obj.position.z, ry, G.dims, 0)), delay: +(G?.d || 0).toFixed(2), wait: +(G?.wait || 0).toFixed(1) }; });
await W(5000); let tk1 = await truckClear(); await W(1500); let tk2 = await truckClear();
ok(tk1.dShow > 1 && Math.abs(tk2.dShow - tk1.dShow) < .05 && tk2.dShow < r.d && !tk1.hit && !tk2.hit && tk2.delay > 1, 'Lkw hält vor dem Auto, keine Überschneidung ' + JSON.stringify({ tk1, tk2, auto: r.d }));
await at([r.p[0] - 9, r.p[1] + 9], Math.atan2(-1, .55), -.12); await W(300);
await snap('07-lkw-wartet');
const tw = await waitFor(() => E(() => window.__tow), 12000);
c = await car('muscle'); const sp2 = spots[c.home];
ok(tw >= 1 && Math.hypot(c.p[0] - sp2[0], c.p[1] - sp2[1]) < .05, 'nach Wartezeit abgeschleppt: Bulldog zurück auf Stellplatz ' + c.home);
await W(2500); const tk3 = await truckClear();
ok(tk3.dShow > tk2.dShow + 2, 'Lkw fährt danach weiter ' + JSON.stringify({ vorher: tk2.dShow, jetzt: tk3.dShow }));
await E(() => { const A = __cc, tr = A.eco.S.trucks[0]; Object.assign(tr, { status: 'dock', t0: 0, dur: 0 }); A.cars.towAfter = 45; if (A.cars.gates) delete A.cars.gates.truck0; });
// Stapler fährt nicht durch ein Auto (vehicles.js: Autos sind Gruppe TRUCK)
await E(() => { const A = __cc; A.buyUpgrade('jack'); A.buyUpgrade('forklift'); A.refresh(); }); await waitFor(() => E(() => !!__cc.vehicles.V.forklift), 8000);
r = await E(() => { const A = __cc, V = A.vehicles.V.forklift, C = A.cars.by.hyper; if (!V) return null; return [A.vehicles._hits(V, C.pos.clone(), 0), A.vehicles._hits(V, C.pos.clone().add(new (A.camera.position.constructor)(C.hw + .2, 0, 0)), Math.PI / 2)]; });
ok(r && r[0] && r[1], 'Stapler: Auto blockiert wie eine Wand ' + JSON.stringify(r));

await E(() => { const A = __cc; A.cars.enter('hyper'); A.cars.camMode = 'chase'; }); await W(1800);
r = await E(() => { const A = __cc, cam = A.camera.position, C = A.cars.mine(); const h = A.phys.inBox({ x: cam.x, y: cam.y, z: cam.z }, { x: .08, y: .08, z: .08 }, { x: 0, y: 0, z: 0, w: 1 }, 0xffffffff).filter(o => o.type !== 'car'); return [h.length, cam.z, C?.id]; });
ok(r[2] === 'hyper' && r[0] === 0, 'Verfolgerkamera in der Garage steckt nicht in einer Wand ' + JSON.stringify(r));
await snap('05-hyper-garage-verfolger');
await E(() => { const A = __cc; A.cars.camMode = 'ego'; }); await W(2400);
await key('KeyE'); await W(300); s = await st();
ok(!s.mine, 'aus dem Hyper ausgestiegen' + (s.mine ? ' (noch drin)' : ''));
await E(() => { const A = __cc, C = A.cars.by.hyper; C.doors.l.hold = 4; }); await at([spots[1][0] - 2.15, 28.0], Math.atan2(-2.15, -3.4), .05); await W(2200);
c = await car('hyper'); r = await E(() => { const D = __cc.cars.by.hyper.doors.l; return [D.kind, D.open]; });
ok(c.doors.l > .97 && r[0] === 'gull' && Math.abs(r[1]) > 1.5, 'Stiletto X: Flügeltür ganz offen, Winkel aus der GLB ' + JSON.stringify([...r, c.doors]));
await snap('06-hyper-fluegeltuer');
// Verkauf blockiert beim Fahren, danach weg
await E(() => __cc.cars.enter('coupe')); await W(200);
r = await E(() => __cc.empAct('sellCar', 'coupe')); ok(!r?.ok, 'Verkauf beim Fahren abgelehnt ' + JSON.stringify(r));
await E(() => { const A = __cc; A.cars.by.coupe.v = 0; A.cars.exit(null, true); }); await W(300);
r = await E(() => __cc.empAct('sellCar', 'coupe')); await W(400); s = await st();
ok(r?.ok && !s.cars.some(c => c.id === 'coupe') && s.cars.length === 2, 'Verkauf: Coupé verschwindet ' + JSON.stringify(s.cars.map(c => c.id)));
// Überlauf-Parkplätze frei
r = await E(() => __cc.cars.overflowFree()); ok(r && r.every(Boolean), 'Überlauf-Parkplätze auf dem Grundstück frei ' + JSON.stringify(r));
// Garage weg → keine Autos sichtbar
r = await E(() => { const A = __cc; delete A.eco.S.upgrades.garage3; A.refresh(); return true; }); await W(400); s = await st();
ok(!s.cars.length, 'ohne Garage keine Autos');

console.log(fails ? `CARS FAIL (${fails})` : 'CARS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
