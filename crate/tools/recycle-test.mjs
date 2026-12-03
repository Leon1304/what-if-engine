// Recycling-Station (js/recycle.js, Modell p_recycle in recycle.glb) im headless Chromium:
//  Station steht (spot_recycle oder Ersatzplatz vor Werkbank 1), ohne Überschneidung (auch mit allen Ausbauten), Standplatz frei, Spieler zielt sie an,
//  Schrottwert 25 % (Einzelteil anteilig vom Bausatz, Aufsatz, Munition, Waffe inkl. Aufsätze), RMB halten = ganze Hand nacheinander,
//  Sicherheitsabfrage (Waffe, Bausatz, Ware für offenen Auftrag: zweiter Klick innerhalb von 2 s), Leergut/Laborware/Kisten abgelehnt mit Hinweis,
//  geworfene Ware im Trichter wird verwertet bzw. (wertvoll) wieder ausgeworfen, Animation/Licht, Speichern/Laden, Gitterbox mit der Lieferung
//  geleert, Koop (Gast verschrottet, Host bucht einmal; Waffe auch beim Gast erst mit zweitem Klick).
//   node crate/tools/recycle-test.mjs [ausgabeordner] [--nocoop]   → endet mit RECYCLE OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const args = process.argv.slice(2), NOCOOP = args.includes('--nocoop');
const out = path.resolve(args.find(a => !a.startsWith('--')) || 'work/crate-recycle'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const URL0 = `http://localhost:${srv.address().port}/index.html?net=local`;
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
const ctx = await browser.newContext({ viewport: { width: 1280, height: 720 } });
const W = ms => new Promise(r => setTimeout(r, ms));
async function open(tag) {
  const page = await ctx.newPage();
  page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log(`  [${tag}] console error: ` + m.text().slice(0, 300)); fails++; } });
  page.on('pageerror', e => { console.log(`  [${tag}] PAGE ERROR: ` + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
  await page.goto(URL0);
  await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 180000 });
  return page;
}
const shot = async (page, n, eye, at) => {
  await page.evaluate(([eye, at]) => { __cc.pause(true); if (eye) { const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); c.updateMatrixWorld(true); __cc.interact.aim(); } }, [eye, at]);
  await W(450); await page.screenshot({ path: path.join(out, n + '.png') }); console.log('  📷 ' + path.join(out, n + '.png'));
  await page.evaluate(() => __cc.pause(false));
};
const wait = (page, f, arg = null, ms = 6000) => page.waitForFunction(f, arg, { timeout: ms, polling: 100 }).then(() => true).catch(() => false);
// Helfer im Browser: Ware in eine Hand, vom Standplatz vor der Station zielen (echter Strahl), Hinweiszeile, Meldungen mitschreiben
const HELP = () => {
  window.__T = []; const ui = __cc.ui, t0 = ui.toast.bind(ui); ui.toast = (text, kind) => { __T.push(String(text)); return t0(text, kind); };
  window.__R = {
    st: () => __cc.recycle.st,
    give(key, n = 1, side = 0, mods = []) { const ia = __cc.interact, out = []; for (let i = 0; i < n; i++) { const it = __cc.items.create(key, mods); __cc.items.stash(it, 'hand'); ia._hand.push(it); out.push(it); } ia.viewKind = null; ia._view(); /* ein Stapel mit beiden Händen, side ungenutzt */ return out.map(x => x.id); },
    clearHands() { const ia = __cc.interact; for (const it of ia.allHand()) __cc.items.remove(it); ia.hand = []; ia._view(); },
    fwd() { const o = __cc.recycle.st.obj; return new o.position.constructor(0, 0, 1).applyQuaternion(o.quaternion); },
    stand() { const o = __cc.recycle.st.obj; return o.position.clone().addScaledVector(this.fwd(), 1.2); },
    aim() { const a = __cc, V = a.camera.position.constructor, e = this.stand().setY(1.62), o = a.recycle.st.obj; a.camera.position.copy(e); a.camera.lookAt(o.position.clone().add(new V(0, .75, 0))); a.camera.updateMatrixWorld(true); a.interact.aim(); return a.interact.target?.owner === a.recycle.st; },
    prompt() { const P = __cc.interact.prompt(); return { title: P.title, sub: P.sub, keys: P.keys.map(k => k.join(':')) }; },
    rmb() { const a = __cc, m0 = a.eco.S.money, n0 = a.recycle.state().n, t0 = __T.length; this.aim(); a.interact.secondary(); return { d: a.eco.S.money - m0, n: a.recycle.state().n - n0, hand: a.interact.hand.length, keys: a.interact.hand.map(x => x.key).join(','), toast: __T.slice(t0).join(' | ') }; },
    // eigene col-Quader gegen alle anderen festen Körper
    hits() {
      const a = __cc, st = a.recycle.st, hits = new Set(); st.obj.updateMatrixWorld(true);
      for (const c of st.cols) { const he = c.shape.halfExtents, t = c.translation(), r = c.rotation();
        for (const o of a.phys.inBox({ x: t.x, y: t.y, z: t.z }, { x: he.x * .97, y: he.y * .97, z: he.z * .97 }, r)) if (o !== st && !o.K && o.type !== 'case') hits.add(o.type + (o.name ? ':' + o.name : '')); }
      return [...hits];
    },
  };
};
const D = 'import("./js/data.js")';

const A = await open('solo');
await A.evaluate(HELP);
await A.evaluate(() => { __cc.settings.quality = 'medium'; __cc.applySettings(); __cc.newGame(); __cc.ui.play?.(); __cc.ui.tut?.skip?.(); __cc.pause(false); __cc.cine?.introAt?.(999); const P = __cc.player; P.enabled = false; P.sync = () => {}; __cc.eco.S.money = 50000; });
await W(1200);

// ---------- 1. Station steht, ohne Überschneidung, Spieler kommt hin ----------
const s1 = await A.evaluate(() => {
  const a = __cc, R = a.recycle, st = R.st, S = R.state(), nav = a.staff?.nav, stand = __R.stand();
  const b1 = a.stations.benches[0]?.st, bstand = b1 ? b1.obj.position.clone().add(new b1.obj.position.constructor(0, 0, 1.1).applyQuaternion(b1.obj.quaternion)) : null;
  const path = nav && bstand ? nav.path(a.world.spawnPose().p.clone(), stand.clone()) : null;
  const pathB = nav && bstand ? nav.path(stand.clone(), bstand) : null;
  return { S, hits: __R.hits(), free: nav ? nav.free(stand, .3) : null, path: !!path, pathB: !!pathB, aimed: __R.aim(), cols: st.cols.length, parts: Object.keys(st.parts).sort().join(','),
    marks: ['m_in', 'm_stand', 'm_out', 'm_win', 'm_bin', 'light_warn'].filter(m => !st.marks[m]), dBench: b1 ? +b1.obj.position.distanceTo(st.obj.position).toFixed(2) : null,
    // Hallen-Marke spot_recycle (Vorschlag A): Platz an der Werkstatt-Nordöffnung, Einwurf zum Fußweg Süd → Fußweg von Werkbank 1 statt Luftlinie
    mark: !!__cc.world.spots.spot_recycle?.ud?.foot, walkB: pathB ? +[stand.clone(), ...pathB].reduce((s, q, i, a) => i ? s + q.distanceTo(a[i - 1]) : 0, 0).toFixed(2) : null };
});
ok(s1.S.placed && s1.S.model && s1.S.spot, `Station p_recycle steht (${s1.S.pos}), ${s1.cols} col-Quader, Teile ${s1.parts}`);
ok(!s1.marks.length, 'alle Marken da' + (s1.marks.length ? ': fehlt ' + s1.marks.join(',') : ''));
if (s1.mark) ok(s1.walkB != null && s1.walkB < 16, `nahe der Werkstatt (Hallen-Marke, Fußweg zu Werkbank 1 ${s1.walkB} m)`);
else ok(s1.dBench != null && s1.dBench < 4, `nahe Werkbank 1 (${s1.dBench} m)`);
ok(!s1.hits.length, 'keine Überschneidung mit Halle, Werkbank, Zäunen, Deko' + (s1.hits.length ? ': ' + s1.hits.join(', ') : ''));
ok(s1.free === true, 'Standplatz vor der Station ist frei');
ok(s1.path && s1.pathB, `Laufweg Start → Station → Werkbank 1 vorhanden (${s1.path}/${s1.pathB})`);
ok(s1.aimed, 'vom Standplatz zielt der Spieler die Station an (echter Strahl)');
await shot(A, '01-station', [1.6, 2.1, 6.4], [0, .8, 9.0]);

// ---------- 2. Hinweis mit leeren Händen ----------
const p0 = await A.evaluate(() => { __R.aim(); return { ...__R.prompt(), want: __cc.t('st.recycle') }; });
ok(p0.title === p0.want && /25/.test(p0.sub) && !p0.keys.some(k => k.startsWith('RMB')), 'Hinweis ohne Ware: ' + JSON.stringify(p0));

// ---------- 3. Einzelteile: Wert anteilig vom Bausatz, RMB halten = ganze Hand ----------
const v3 = await A.evaluate(async D => { const d = await import('./js/data.js'); return { part: Math.round(d.WEAPONS.falcon.kit / d.partsOf('falcon').length * .25), mod: Math.round(d.MODS.reddot.buy * .25), ammo: Math.round(d.AMMO.a9.buy * .25),
  kest: Math.round(d.WEAPONS.kestrel.buy * .25), falconM: Math.round((d.WEAPONS.falcon.buy + d.MODS.reddot.buy) * .25), kit: Math.round(d.WEAPONS.vexp9.kit * .25), light: Math.round(d.MODS.light.buy * .25) }; });
const d1 = await A.evaluate(() => { __R.give('p:falcon.barrel', 3); __R.aim(); const pr = __R.prompt(); return { pr, r: __R.rmb(), why: __cc.eco.S.log.at(-1)?.why }; });
ok(d1.pr.keys.some(k => new RegExp('^RMB:.*\\$' + v3.part).test(k)) && /\$/.test(d1.pr.sub), 'Hinweis mit Einzelteil: ' + d1.pr.sub + ' · ' + d1.pr.keys.join(' | '));
ok(d1.r.d === v3.part && d1.r.n === 1 && d1.r.hand === 2 && d1.why === 'recycle', `Einzelteil Falcon-Lauf: +$${d1.r.d} (erwartet ${v3.part}, Buchung ${d1.why}), Hand ${d1.r.hand}`);
ok(/\+\$\d+/.test(d1.r.toast), 'Meldung: ' + d1.r.toast);
let calls = 0, got = 0; for (let i = 0; i < 12 && got < 2; i++) { const r = await A.evaluate(() => __R.rmb()); calls++; got += r.n; await W(140); }
const h3 = await A.evaluate(() => __cc.interact.hand.length);
ok(got === 2 && h3 === 0 && calls > 2, `RMB gehalten: restliche ${got} Teile nacheinander verschrottet (${calls} Wiederholungen), Hand leer`);
await W(450);   // Zuführpause (FEED 0,32 s) nach dem letzten Stück abwarten
const d2 = await A.evaluate(() => { __R.give('m:reddot', 1); const a = __R.rmb(); return a; });
await W(400);
const d3 = await A.evaluate(() => { __R.give('a:a9', 1); return __R.rmb(); });
ok(d2.d === v3.mod && d3.d === v3.ammo, `Aufsatz Red Dot +$${d2.d} (${v3.mod}), Munition 9 mm +$${d3.d} (${v3.ammo})`);
const an = await A.evaluate(() => __cc.recycle.state());
ok(an.cycling && an.lit, 'Schneidzyklus läuft, Warnleuchte an');
await W(250);
const rot = await A.evaluate(() => { const P = __cc.recycle.st.parts; return { r: P.roll_l && !P.roll_l.quaternion.equals(P.roll_l.userData.rest), sc: !!P.scrap?.visible }; });
ok(rot.r && rot.sc, `Walzen drehen (${rot.r}), Schrotthaufen sichtbar (${rot.sc})`);
await shot(A, '02-cycle', [.9, 1.6, 7.3], [.1, .7, 9.0]);

// ---------- 4. Sicherheitsabfrage: Waffe, Waffe mit Aufsatz, Bausatz ----------
await W(500);
const w1 = await A.evaluate(() => { __R.give('w:kestrel', 1); __R.aim(); const pr0 = __R.prompt(); const r = __R.rmb(); return { pr0, r, pr1: __R.prompt() }; });
ok(w1.r.d === 0 && w1.r.hand === 1 && /2/.test(w1.r.toast), `Waffe: erster Klick verschrottet nicht (Geld ${w1.r.d}, Hand ${w1.r.keys}), Meldung: ` + w1.r.toast);
ok(w1.pr0.keys.some(k => k.startsWith('RMB:')) && w1.pr1.keys.join() !== w1.pr0.keys.join(), `HUD: vorher „${w1.pr0.keys[0]}“, nach dem Klick „${w1.pr1.keys[0]}“`);
const w1h = await A.evaluate(() => __R.rmb());   // gleich danach (gehalten) → nichts
ok(w1h.d === 0 && w1h.hand === 1, 'RMB gehalten bestätigt nicht');
await W(450);
const w2 = await A.evaluate(() => __R.rmb());
ok(w2.d === v3.kest && w2.hand === 0, `zweiter Klick innerhalb von 2 s: +$${w2.d} (${v3.kest})`);
await W(400);
const w3 = await A.evaluate(() => { __R.give('w:falcon', 1, 0, ['reddot']); return __R.rmb(); });
await W(2300);
const w4 = await A.evaluate(() => __R.rmb());
ok(w3.d === 0 && w4.d === 0 && w4.hand === 1, 'zweiter Klick nach mehr als 2 s fragt neu');
await W(450);
const w5 = await A.evaluate(() => __R.rmb());
ok(w5.d === v3.falconM && w5.hand === 0, `Falcon mit Red Dot: +$${w5.d} (${v3.falconM})`);
await W(400);
const k1 = await A.evaluate(() => { __R.give('k:vexp9', 1); return __R.rmb(); }); await W(450);
const k2 = await A.evaluate(() => __R.rmb());
ok(k1.d === 0 && k2.d === v3.kit, `Bausatz Vex P9: erst nach zweitem Klick +$${k2.d} (${v3.kit})`);

// ---------- 5. Ware für einen offenen Auftrag ----------
await W(400);
const o1 = await A.evaluate(() => { const a = __cc, off = a.eco.offers().find(o => o.lines.some(l => l.key === 'a:a9')); if (!off) return null; const r = a.acceptOffer(off.id); __R.give('a:a9', 2); return { ok: r.ok, r: __R.rmb() }; });
ok(o1 && o1.ok && o1.r.d === 0 && o1.r.hand === 2, 'Munition für den offenen Auftrag: erst Abfrage · ' + (o1?.r.toast || 'kein Angebot mit 9 mm'));
await W(450);
const o2 = await A.evaluate(() => __R.rmb());
let o3n = 0; for (let i = 0; i < 6 && o3n < 1; i++) { await W(140); o3n += (await A.evaluate(() => __R.rmb())).n; }
ok(o2.d === v3.ammo && o3n === 1, `nach Bestätigung: +$${o2.d}, beim Weiterhalten ohne neue Abfrage (${o3n})`);
const o4 = await A.evaluate(() => { __R.give('p:vexp9.barrel', 1); return __R.rmb(); });
ok(o4.d === 0 && o4.hand === 1, 'Einzelteil einer Auftragswaffe (Vex P9): Abfrage');
await A.evaluate(() => __R.clearHands());

// ---------- 6. Abgelehnt: Leergut, Laborware, Kisten ----------
await W(900);
const e1 = await A.evaluate(() => { __R.give('e:tray', 1); __R.aim(); const pr = __R.prompt(); const r = __R.rmb(); return { pr, r, want: __cc.t('recycle.toast.empty') }; });
ok(e1.r.d === 0 && e1.r.hand === 1 && e1.r.toast.includes(e1.want) && e1.pr.keys.some(k => k.startsWith('RMB:')), 'Leergut abgelehnt mit Hinweis auf die Rückgabe: ' + e1.r.toast);
await A.evaluate(() => __R.clearHands()); await W(900);
const l1 = await A.evaluate(() => { __R.give('i:seeds', 1); const r = __R.rmb(); return { r, want: __cc.t('recycle.toast.lab') }; });
ok(l1.r.d === 0 && l1.r.hand === 1 && l1.r.toast.includes(l1.want), 'Laborware abgelehnt: ' + l1.r.toast);
await A.evaluate(() => __R.clearHands()); await W(900);
const c1 = await A.evaluate(() => { const a = __cc, C = a.cases.all()[0]; if (!C) return null; const ia = a.interact; ia.carry = C; const r = __R.rmb(); const pr = __R.prompt(); ia.carry = null; return { r, pr, want: a.t('recycle.toast.case'), world: C.state }; });
ok(c1 && c1.r.toast.includes(c1.want) && c1.world === 'world', 'Auftragskiste nicht angenommen (bleibt, wo sie ist): ' + (c1?.r.toast || 'keine Kiste'));

// ---------- 7. Geworfene Ware im Trichter ----------
const t0 = await A.evaluate(() => { const a = __cc, st = a.recycle.st, m = a.world.markWorld(st, 'm_in'), it = a.items.create('m:light');
  a.items.free(it, m.p.clone().add(new m.p.constructor(0, .3, 0)), st.obj.quaternion.clone()); return { n: a.recycle.state().n, paid: a.recycle.state().paid, id: it.id }; });
ok(await wait(A, n => __cc.recycle.state().n === n + 1, t0.n, 6000), 'in den Trichter gefallener Aufsatz wird verwertet');
ok(await A.evaluate(t => __cc.recycle.state().paid - t.paid === t.v && !__cc.items.map.has(t.id), { ...t0, v: v3.light }), `und bringt $${v3.light}`);
const g0 = await A.evaluate(() => { const a = __cc, ia = a.interact; __R.give('m:comp', 1); const st = a.recycle.st, o = st.obj;
  const V = o.position.constructor, e = __R.stand().setY(1.62); a.camera.position.copy(e); a.camera.lookAt(a.world.markWorld(st, 'm_in').p.clone().add(new V(0, .35, 0))); a.camera.updateMatrixWorld(true); ia.aim(); ia.throwOne();
  return { n: a.recycle.state().n }; });
ok(await wait(A, n => __cc.recycle.state().n === n + 1, g0.n, 6000), 'per G in den Trichter geworfener Kompensator wird verwertet');
const j0 = await A.evaluate(() => { const a = __cc, st = a.recycle.st, m = a.world.markWorld(st, 'm_in'), it = a.items.create('w:brute');
  a.items.free(it, m.p.clone().add(new m.p.constructor(0, .3, 0)), st.obj.quaternion.clone()); return { id: it.id, money: a.eco.S.money, n: a.recycle.state().n }; });
await W(1800);
const j1 = await A.evaluate(j => { const a = __cc, it = a.items.map.get(j.id), st = a.recycle.st, o = st.obj; o.updateMatrixWorld(true);
  const l = it ? it.pose.p.clone().applyMatrix4(o.matrixWorld.clone().invert()) : null; return { alive: !!it, free: it?.state === 'free', dz: l ? +l.z.toFixed(2) : null, money: a.eco.S.money - j.money, n: a.recycle.state().n - j.n }; }, j0);
ok(j1.alive && j1.free && j1.money === 0 && j1.n === 0 && j1.dz > .4, `geworfene Waffe wird wieder nach vorn ausgeworfen (z lokal ${j1.dz}), kein Geld`);

// ---------- 8. Speichern / Laden ----------
const sl = await A.evaluate(() => {
  const a = __cc, before = a.recycle.state(); a.save('2');
  a.newGame(); const fresh = a.recycle.state();
  a.load('2'); const after = a.recycle.state(); const P = a.player; P.enabled = false; P.sync = () => {};
  return { before, fresh, after };
});
ok(sl.fresh.n === 0 && sl.fresh.paid === 0 && sl.fresh.placed, 'neues Spiel: Zähler leer, Station steht');
ok(sl.after.n === sl.before.n && sl.after.paid === sl.before.paid && sl.after.bin === sl.before.bin && sl.after.placed, `geladen: ${sl.after.n} Stück, $${sl.after.paid}, Gitterbox ${sl.after.bin}`);
const old = await A.evaluate(() => { const a = __cc, d = JSON.parse(JSON.stringify(a.snapshot())); delete d.eco.recycle; localStorage.setItem('crate.save.9', JSON.stringify(d)); return 1; });
const ol = await A.evaluate(() => { const a = __cc, r = a.load('9'); const P = a.player; P.enabled = false; P.sync = () => {}; return { r, st: a.recycle.state() }; });
ok(ol.r !== false && ol.st.n === 0 && ol.st.placed, 'alter Stand ohne Recycling-Daten lädt (Zähler 0)' + (ol.r === false ? ' (Slot-Schlüssel?)' : ''));
await A.evaluate(() => { __cc.load('2'); const P = __cc.player; P.enabled = false; P.sync = () => {}; });

// ---------- 9. Gitterbox wird mit der nächsten Lieferung geleert ----------
await A.evaluate(() => { __cc.pause(false); __cc.order({ 'a:a9': 1 }); __cc.timeScale = 6; });
ok(await wait(A, () => __cc.recycle.state().bin === 0, null, 15000), 'Lieferung kam: Gitterbox geleert');
await A.evaluate(() => { __cc.timeScale = 1; });

// ---------- 10. Koop: Gast verschrottet, Host bucht einmal ----------
if (!NOCOOP) {
  await A.evaluate(() => { __cc.settings.quality = 'low'; __cc.applySettings(); });
  const B = await open('gast');
  await B.evaluate(HELP);
  await B.evaluate(() => { __cc.settings.quality = 'low'; __cc.settings.intro = false; __cc.applySettings(); });
  const room = await A.evaluate(async () => { const r = await __cc.coop.openRoom(); return { ok: r?.ok !== false && !!__cc.coop.host, code: __cc.coop.code }; });
  ok(room.ok, 'Koop-Raum offen ' + room.code);
  const jr = await B.evaluate(c => __cc.coop.joinRoom(c, 'Bea', 2), room.code);
  ok(jr.ok && await wait(B, () => __cc.coop.guest, null, 30000), 'Gast ist drin');
  await W(1200);
  ok(await B.evaluate(() => !!__cc.recycle.st && __cc.recycle.state().placed), 'Gast sieht die Station');
  await B.evaluate(() => { const a = __cc, s = __R.stand(); a.player.spawn(s, 0); a.pause(false); });
  await W(900);
  ok(await wait(A, () => [...__cc.coop.players.values()].some(x => x.w && !x.pending), null, 10000), 'Host sieht die Gast-Figur');
  const gid = await A.evaluate(() => { const P = [...__cc.coop.players.values()].find(x => x.w && !x.pending), ids = [];
    for (const k of ['m:holo']) { const it = __cc.items.create(k); __cc.items.stash(it, 'hand'); ids.push(it); } P.hand = ids;   /* ein Stapel: eine Warenart */ __cc.coop.sync.hostTick(0, true); return P.id; });
  ok(await wait(B, () => __cc.interact.allHand().length === 1, null, 4000), 'Gast hält Holo Sight');
  const h0 = await A.evaluate(() => ({ n: __cc.recycle.state().n, paid: __cc.recycle.state().paid, log: __cc.eco.S.log.filter(e => e.why === 'recycle').length }));
  await B.evaluate(() => { __cc.pause(true); __R.aim(); __cc.interact.secondary(); __cc.pause(false); });
  ok(await wait(A, n => __cc.recycle.state().n === n + 1, h0.n, 4000), 'Host: Holo Sight des Gasts verschrottet');
  const hv = await A.evaluate(async () => Math.round((await import('./js/data.js')).MODS.holo.buy * .25));
  await W(500);
  const h1 = await A.evaluate(id => ({ n: __cc.recycle.state().n, paid: __cc.recycle.state().paid, log: __cc.eco.S.log.filter(e => e.why === 'recycle').length, hand: __cc.coop.players.get(id).hand.length, mine: __cc.interact.allHand().length }), gid);
  ok(h1.paid - h0.paid === hv && h1.log - h0.log === 1 && h1.hand === 0 && h1.mine === 0, `Host bucht genau einmal +$${h1.paid - h0.paid} (${hv}), Gast-Hand ${h1.hand}, Host-Hände ${h1.mine}`);
  // Waffe beim Gast: erster Klick fragt, zweiter (nach Pause) verschrottet
  await A.evaluate(id => { const P = __cc.coop.players.get(id), it = __cc.items.create('w:hornet'); __cc.items.stash(it, 'hand'); P.hand = [it]; __cc.coop.sync.hostTick(0, true); }, gid);
  ok(await wait(B, () => __cc.interact.allHand().length === 1 && __cc.interact.allHand()[0].key === 'w:hornet', null, 4000), 'Gast hält die Hornet');
  await W(300);
  await B.evaluate(() => { __cc.pause(true); __R.aim(); __cc.interact.secondary(); __cc.pause(false); });
  await W(700);
  const h2 = await A.evaluate(() => __cc.recycle.state().n);
  await B.evaluate(() => { __cc.pause(true); __R.aim(); __cc.interact.secondary(); __cc.pause(false); });
  ok(h2 === h1.n && await wait(A, n => __cc.recycle.state().n === n + 1, h1.n, 4000), 'Gast-Waffe erst mit dem zweiten Klick verschrottet');
  ok(await wait(B, n => __cc.recycle.state().n === n + 1 && __cc.interact.allHand().length === 0, h1.n, 4000), 'Gast sieht den Zähler und hat leere Hände');
  const gm = await Promise.all([A, B].map(p => p.evaluate(() => __cc.eco.S.recycle.paid)));
  ok(gm[0] === gm[1], `Erlös gleich bei Host und Gast ($${gm[0]})`);
  await B.close();
  await A.evaluate(() => __cc.coop.leave?.('quiet'));
}

// ---------- 11. Mit allen Ausbauten: weiterhin keine Überschneidung ----------
const s11 = await A.evaluate(async () => { const d = await import('./js/data.js'), a = __cc; for (const id of Object.keys(d.UPGRADES)) a.eco.S.upgrades[id] = true; a.refresh(); await new Promise(r => setTimeout(r, 800)); return { hits: __R.hits(), free: a.staff.nav.free(__R.stand(), .3), aimed: __R.aim() }; });
ok(!s11.hits.length && s11.free && s11.aimed, 'alle Ausbauten: keine Überschneidung, Standplatz frei' + (s11.hits.length ? ': ' + s11.hits.join(', ') : ''));
await shot(A, '03-all-upgrades', [3.4, 3.0, 5.0], [.3, .6, 9.0]);

ok(fails === 0, 'keine Fehler'); console.log(fails ? 'RECYCLE FAIL' : 'RECYCLE OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
