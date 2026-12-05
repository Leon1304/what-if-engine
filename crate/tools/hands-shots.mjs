// Bildprüfung der eigenen Hände (hands.js): leer, Karton/Stapel, kleine Ware, Pistole, Gewehr, Waffen-Bündel (2…8 gleiche Waffen), Kiste tragen,
// Hebel am Schaltpult, Laptop, Ansehen-Modus, dicht vor der Wand (darf nie durchstechen), Blick nach unten (eigener Körper, egobody.js). Prüft nebenbei Fehler und Grundlagen.
//   node crate/tools/hands-shots.mjs [ausgabeordner] [--only=name,name]   → Bilder nach work/crate-hands/, endet mit HANDS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-hands'); fs.mkdirSync(out, { recursive: true });
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let errs = 0, fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { errs++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if ((m.type() === 'error' || /GL_INVALID|Feedback loop/.test(m.text())) && !/404|fonts|fehlt/.test(m.text())) { errs++; console.log('  console: ' + m.text().slice(0, 200)); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const want = n => !only.length || only.includes(n);
const snap = async n => { await page.screenshot({ path: path.join(out, n + '.png') }); console.log('📷 ' + path.join(out, n + '.png')); };
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => {
  const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); delete A.settings.intro; A.light?.setTime?.(.45);
  document.getElementById('ui').style.visibility = 'hidden';
  window.__give = (key, n = 1, mods = []) => { const ia = A.interact; for (const it of ia.allHand()) A.items.remove(it); ia.hand = []; for (let i = 0; i < n; i++) { const it = A.items.create(key, mods); A.items.stash(it, 'hand'); ia.hand.push(it); } ia.viewKind = '-'; ia._view(); };
  window.__empty = () => { const ia = A.interact; for (const it of ia.allHand()) A.items.remove(it); ia.hand = []; ia.viewKind = 'x'; ia._view(); };   // 'x': leere Hand hat die Kennung '-' – sonst bliebe die alte Ansicht stehen
  // Spieler an Punkt p (Füße), Blick auf Punkt t
  window.__at = (p, t) => { const P = A.player, V = A.camera.position.constructor; P.spawn(new V(...p), Math.atan2(-(t[0] - p[0]), -(t[2] - p[2]))); P.pitch = Math.atan2(t[1] - (p[1] + P.eye), Math.hypot(t[0] - p[0], t[2] - p[2])); P.sync(0); };
});
const st = await E(() => ({ ok: __cc.hands?.ok, arms: __cc.hands?.arms?.length, missing: [...(window.__ccMissing || [])] }));
ok(st.ok && st.arms === 2, 'hands.glb geladen, zwei Arme');
// Blick in die Halle (vom Spawn)
const look = async () => E(() => { const sp = __cc.world.spawnPose(); const p = sp.p, y = sp.yaw + Math.PI; __at([p.x, p.y, p.z], [p.x - Math.sin(y) * 4, 1.0, p.z - Math.cos(y) * 4]); });
const shot = async (name, pre, wait = 700) => { if (!want(name)) return; await look(); await E(pre); await W(wait); await snap(name); };

await shot('idle', () => __empty());
await shot('carton', () => __give('a:a9', 3));
await shot('kit', () => __give('k:kestrel', 1));
await shot('small', () => __give('m:reddot', 1));
await shot('pistol', () => __give('w:vexp9', 1, ['rmr']));
await shot('rifle', () => __give('w:kestrel', 1, ['reddot', 'vgrip']));
await shot('falcon-visier-laser', () => __give('w:falcon', 1, ['holo', 'laser', 'comp', 'vgrip', 'extmag']));   // linke Seite + Oberseite zur Kamera: alle Aufsätze sichtbar
await shot('falcon-visier-lampe', () => __give('w:falcon', 1, ['reddot', 'light']));
await shot('pistol-lampe', () => __give('w:vexp9', 1, ['rmr', 'combo_p', 'comp_p']));
await shot('pistols', () => __give('w:duke45', 2));
// Waffen-Bündel (gleiche Waffen zwischen beiden Händen): 4 und 8 Pistolen, 6 MPs, 3 und 5 Gewehre, 5 Flinten; 6 Munitionsschachteln, 2 Tabletts
await shot('bundle-pistols4', () => __give('w:duke45', 4));
await shot('bundle-pistols8', () => __give('w:vexp9', 8));
await shot('bundle-smg6', () => __give('w:hornet', 6));
await shot('bundle-rifles3', () => __give('w:kestrel', 3));
await shot('bundle-rifles5', () => __give('w:falcon', 5, ['reddot']));
await shot('bundle-shotguns5', () => __give('w:brute', 5));
await shot('carton6', () => __give('a:a9', 6));
await shot('kit2', () => __give('k:kestrel', 2));
// Kiste tragen: Auftrag annehmen, Kiste versiegeln, aufnehmen
if (want('case')) {
  await E(() => { __empty(); const A = __cc; A.acceptOffer(A.eco.offers()[0].id); const C = A.cases.all()[0]; C.sealed = true; C.want = 0; A.cases._rebody?.(C);
    if (A.cases.pick(C)) { A.interact.carry = C; A.camera.add(C.obj); A.player.slow = .72; } });
  await look(); await W(800); await snap('case');
  await E(() => { const ia = __cc.interact; if (ia.carry) { const C = ia.carry; __cc.camera.remove(C.obj); __cc.scene.add(C.obj); __cc.cases.drop(C, __cc.player.pos.clone().add(new C.obj.position.constructor(1.5, .1, 0)), C.obj.quaternion.clone().identity()); ia.carry = null; __cc.player.slow = 1; } });
}
// Wand: dicht davor, Stapel in der Hand (Hände/Ware dürfen nicht abgeschnitten werden)
if (want('wall')) {
  await E(async () => { __give('a:a762', 3); const A = __cc, sp = A.world.spawnPose().p, V = A.camera.position.constructor, { G } = await import('/js/physics.js');
    // nächste Wand: Strahl (nur feste Geometrie) aus Augenhöhe in 16 Richtungen, die kürzeste nehmen; Spieler 36 cm davor
    let best = null; for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2, d = new V(Math.sin(a), 0, Math.cos(a)), o = new V(sp.x, 1.5, sp.z); const h = A.phys.ray(o, d, 30, (0xffff << 16) | G.STATIC); if (h && h.toi > .4 && (!best || h.toi < best.toi)) best = { toi: h.toi, d }; }
    const p = new V(sp.x, 0, sp.z).addScaledVector(best.d, best.toi - .36); __at([p.x, 0, p.z], [p.x + best.d.x * 3, 1.25, p.z + best.d.z * 3]); });
  await W(700); await snap('wall');
}
// Hebel am Schaltpult (Hand folgt dem echten Knauf)
if (want('lever')) {
  await E(() => { __empty(); const S = __cc.stations, W2 = __cc.world, st = S.panel; const s = W2.markWorld(st, 'm_stand').p, t = W2.markWorld(st, 'm_lever').p;
    __at([s.x, 0, s.z], [t.x, t.y - .15, t.z]); S.chuteQueue.length || S.chuteQueue.push({ key: 'a:a9', mods: [] }); S.pullLever(); });
  await W(330); await snap('lever');
  await W(1500);
}
// Laptop: Tipp-Bewegung hinter der Oberfläche
if (want('laptop')) {
  // Laptop auf dem Büro-Bildschirm (laptop3d): vor den Schreibtisch stellen, 3D erzwingen (Tests laufen sonst flach)
  await E(() => { __empty(); const A = __cc, st = A.stations.desk, m = st && A.world.markWorld(st, 'm_screen'); if (m) { const V = A.camera.position.constructor, n = new V(0, 0, 1).applyQuaternion(m.q); const p = m.p.clone().addScaledVector(n, .9); __at([p.x, 0, p.z], [m.p.x, m.p.y, m.p.z]); }
    A.settings.laptop3d = true; document.getElementById('ui').style.visibility = ''; A.ui.openLaptop(); });
  await W(2200); await snap('laptop');
  await E(() => { __cc.ui.closeLaptop(); document.getElementById('ui').style.visibility = 'hidden'; __cc.pause(false); delete __cc.settings.laptop3d; }); await W(1200);
}
// Ansehen-Modus (Waffe mit Mods)
if (want('inspect') || want('inspect-2')) {
  await E(() => { const sp = __cc.world.spawnPose(); const p = sp.p, y = sp.yaw + Math.PI * .5; __at([p.x, p.y, p.z], [p.x - Math.sin(y) * 4, 1.1, p.z - Math.cos(y) * 4]); }); await E(() => { __give('w:kestrel', 1, ['scope4', 'supp_r', 'vgrip']); });
  await W(300);
  const on = await E(() => { __cc.ui.mode = 'play'; return __cc.hands.enter(); });
  ok(on, 'Ansehen startet');
  await W(800); if (want('inspect')) await snap('inspect');
  await E(() => { __cc.hands.iy = 2.4; __cc.hands.ip = -.3; }); await W(600); if (want('inspect-2')) await snap('inspect-2');
  await E(() => __cc.hands.exit()); await W(500);
  const back = await E(() => !__cc.hands.inspecting && __cc.player.enabled);
  ok(back, 'Ansehen beendet, Steuerung wieder frei');
}
if (want('inspect-ammo')) { await look(); await E(() => { __give('a:a556', 2); __cc.hands.enter(); }); await W(800); await snap('inspect-ammo'); await E(() => __cc.hands.exit()); await W(400); }
// kurze Bewegungen: Greifen, Schrauben, Deckel
for (const [n, ev, wait] of [['anim-pick', 'pick', 150], ['anim-screw', 'asmStep', 350], ['anim-lid', 'lid', 380], ['anim-throw', 'throw', 160]]) {
  if (!want(n)) continue;
  await look(); await E(([ev]) => { if (ev === 'throw' || ev === 'pick') __give('a:a9', 1); else __empty(); __cc.events(ev, { open: true }); }, [ev]); await W(wait); await snap(n);
}
// Eigener Körper (egobody.js): beim Blick nach unten Beine und Schuhe im Bild, beim Blick geradeaus nichts davon
if (want('down') || want('down-walk')) {
  const feet = async pitch => E(p => { const A = __cc, P = A.player; P.pitch = p; P.sync(0); return new Promise(r => setTimeout(() => {
    const w = A.egoBody?.w; if (!w?.obj.visible) return r(null); A.camera.updateMatrixWorld(true); w.obj.updateMatrixWorld(true);
    r(['shin_l', 'shin_r'].map(n => { const v = w.parts[n].localToWorld(new A.camera.position.constructor(0, -.42, .06)).project(A.camera); return Math.abs(v.x) < 1 && Math.abs(v.y) < 1 && v.z < 1; })); }, 900)); }, pitch);
  await look(); await E(() => __empty());
  const lvl = await feet(-.05), dn = await feet(-1.25);
  ok(lvl && !lvl.some(Boolean), 'geradeaus: keine Schuhe im Bild');
  ok(dn && dn.every(Boolean), 'nach unten: beide Schuhe im Bild');
  if (want('down')) await snap('down');
  if (want('down-walk')) { await E(() => { __cc.player.keys.KeyW = true; }); await W(700); await snap('down-walk'); await E(() => { __cc.player.keys.KeyW = false; }); await W(300); }
}
// Putzzeug: Mopp mit beiden Fäusten am Stiel (Abstand Faustmitte – Stielachse), Kopf beim Blick nach unten im Bild; Eimer hängt an der rechten Faust
if (want('mop') || want('mop-down') || want('bucket')) {
  const onStick = () => E(() => { const H = __cc.hands, m = H.hold?.meshes?.[0]; if (H.hold?.mode !== 'mop' || !m) return null; m.updateMatrix();
    const V = m.position.constructor, a = new V(-.6, .025, 0).applyMatrix4(m.matrix), b = new V(.4, .025, 0).applyMatrix4(m.matrix), d = b.clone().sub(a).normalize();
    return H.arms.map(A => { const f = new V(-.002, -.03, -.066).applyQuaternion(A.p.hand.quaternion).add(A.p.hand.position).sub(a); return +f.sub(d.clone().multiplyScalar(f.dot(d))).length().toFixed(3); }); });
  await look(); await E(() => __give('c:mop', 1)); await W(800); if (want('mop')) await snap('mop');
  let g = await onStick(); ok(g && g.every(x => x < .05), `Mopp: beide Fäuste am Stiel (${g})`);
  await E(() => { __cc.player.pitch = -.95; __cc.player.sync(0); __cc.events('wipe', {}); }); await W(900); if (want('mop-down')) await snap('mop-down');
  g = await onStick(); ok(g && g.every(x => x < .05), `Mopp beim Wischen nach unten: beide Fäuste am Stiel (${g})`);
  const head = await E(() => { const m = __cc.hands.hold.meshes[0]; m.updateMatrixWorld(true); const v = new m.position.constructor(.6, 0, 0).applyMatrix4(m.matrixWorld).project(__cc.camera); return Math.abs(v.x) < 1 && Math.abs(v.y) < 1; });
  ok(head, 'Mopp: Kopf beim Blick nach unten im Bild');
  await look(); await E(() => __give('c:bucket', 1)); await W(800); if (want('bucket')) await snap('bucket');
  const bk = await E(() => { const H = __cc.hands, m = H.hold?.meshes?.[0], A = H.arms[0].p.hand, V = m.position.constructor; m.updateMatrix();
    return H.hold.mode === 'bucket' && new V(0, .432, 0).applyMatrix4(m.matrix).distanceTo(new V(-.002, -.03, -.066).applyQuaternion(A.quaternion).add(A.position)) < .02; });
  ok(bk, 'Eimer: Henkel in der rechten Faust');
}
// Verzehren: Kaffee zum Mund (Becher in der Hand sichtbar, danach weg); E an einer Wand ohne Aktion → keine Handbewegung
if (want('drink')) {
  await look(); await E(() => { __give('f:coffee', 1); }); await W(600);
  await E(() => __cc.consume._key('KeyF', __cc.interact)); await W(750); await snap('drink');
  const mid = await E(() => { window.__eatM = __cc.hands.eat?.m; return !!__eatM?.visible && __eatM.parent === __cc.hands.root; });
  await W(1500); const end = await E(() => !__cc.hands.eat && !__eatM.parent);
  ok(mid && end, 'Trinken: Becher am Mund sichtbar, danach entfernt');
  const n0 = await E(() => { __empty(); const sp = __cc.world.spawnPose(); __cc.player.spawn(sp.p, sp.yaw + Math.PI / 2); __cc.player.pitch = 0; __cc.player.sync(0); __cc.interact.aim(); const n = __cc.hands.ev.length; __cc.hands.poke(); return [__cc.interact.prompt().keys.some(k => k[0] === 'E'), __cc.hands.ev.length - n]; });
  ok(n0[0] || n0[1] === 0, 'E ohne Aktion: keine Handbewegung');
}
// Pizza: ein Stück aus dem Karton zum Mund (Karton bleibt), Verbandskasten: rechte Hand hebt ihn, linke greift hinein
if (want('pizza') || want('kit')) {
  for (const [id, n, at] of [['pizza', 'pizza', 700], ['medkit', 'kit', 750]]) {
    await look(); await E(i => { __give('f:' + i, 1); }, id); await W(600);
    await E(() => __cc.consume._key('KeyF', __cc.interact)); await W(at);
    const r = await E(() => { const H = __cc.hands, m = H.eat?.m; window.__eatM = m; if (!m?.visible) return null; m.updateMatrixWorld(true);
      const p = m.getWorldPosition(new m.position.constructor()).project(__cc.camera); return [+p.x.toFixed(2), +p.y.toFixed(2), H.hold?.mode || null]; });
    if (want(n)) await snap(id === 'medkit' ? 'medkit' : n);
    await W(1800); const end = await E(() => !__cc.hands.eat && !__eatM?.parent);
    ok(r && Math.abs(r[0]) < .9 && Math.abs(r[1]) < .9 && end, `${id}: Ware/Stück in der Hand im Bild, danach entfernt ${JSON.stringify(r)}`);
  }
}
if (want('dip')) { await look(); await E(() => { __give('c:mop', 1); }); await W(700); await E(() => __cc.events('dip', {})); await W(200); await snap('dip'); }
ok(errs === 0, 'keine Seitenfehler');
await browser.close(); srv.close();
console.log(fails ? 'HANDS FEHLER' : 'HANDS OK'); process.exit(fails ? 1 : 0);
