// Radio (Leon 04.12.2026): sechs Sender mit eingebauten Liedern, Raumklang, mitnehmen/abstellen, lauter/leiser, an/aus, Speichern/Laden.
//   Prüft: jeder Sender erzeugt Klang ohne Fehler (Pegel am Ausgang gemessen), leiser mit Entfernung, Wand dämpft, Panorama links/rechts,
//   Lautstärke 0–100 %, Mitnehmen (Radio aus der Welt, Musik läuft in der Hand weiter), Abstellen nur auf freien, ebenen Flächen,
//   Platz/Sender/Lautstärke überstehen Speichern/Laden, alter Spielstand ohne neue Felder lädt, Kosten je Takt klein, nichts hörbar → nichts erzeugt.
//   Bilder nach work/crate-radio/ (oder Ausgabeordner).   node crate/tools/radio-test.mjs [ausgabeordner]   → endet mit RADIO OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-radio'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
let fails = 0; const ok = (c, m, x) => { console.log((c ? '✓ ' : '✗ ') + m + (x !== undefined && !c ? '  ' + JSON.stringify(x) : '')); if (!c) fails++; return c; };
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { console.log('  console error: ' + m.text()); fails++; } });
page.on('pageerror', e => { console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 5).join('\n')); fails++; });
const W = (ms = 300) => page.waitForTimeout(ms), E = (f, a) => page.evaluate(f, a);
const shot = async name => { await page.screenshot({ path: path.join(out, name + '.png') }); console.log('  📷 ' + path.join(out, name + '.png')); };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await page.mouse.click(5, 5);   // Nutzergeste → AudioContext
await E(() => {
  const A = __cc; A.settings.intro = false; A.settings.quality = 'low'; A.applySettings(); A.newGame(); A.ui.play(); A.ui.tut?.skip?.(); A.pause(false); A.cine?.introAt?.(999);
  A.eco.S.tut = 99; A.eco.S.pcTour = 'done'; A.eco.S.money = 5e6; A.eco.S.xp = 1e6;
  A.hallEvents && (A.hallEvents.auto = false); if (A.randomEvents?.E) A.randomEvents.E.gap = 1e12;
  const P = A.player; P.enabled = false; P.sync = () => {};
  A.audio.unlock(); A.audio.setVolume(.8, .4);
  // Messpunkt hinter der Radiokette: Analyser am Ausgang (Kompressor)
  const c = A.audio.ctx; window.__an = c.createAnalyser(); __an.fftSize = 2048; A.audio.out.connect(__an);
  window.__lvl = () => { const a = new Float32Array(__an.fftSize); __an.getFloatTimeDomainData(a); let s = 0; for (const v of a) s += v * v; return Math.sqrt(s / a.length); };
  window.__cam = (e, at) => { A.camera.position.set(...e); A.camera.lookAt(...at); A.camera.updateMatrixWorld(); A.player.pos?.set?.(e[0], 0, e[2]); };
  window.__RD = A.evRadio;
});
await W(600);
const st0 = await E(() => ({ n: __cc.world.stations.filter(s => s.type === 'radio').length, ctx: __cc.audio.ctx?.state, info: __RD.info(), pB: __RD.rb?.obj.position.toArray() }));
ok(st0.n === 2 && st0.ctx === 'running', `zwei Radios aufgestellt, Audio läuft (${st0.ctx})`, st0);
const pB = st0.pB;

// ---------- Sender: alle sechs erzeugen Klang ----------
await E(p => { __cc.audio.setVolume(.8, 0); __cam([p[0] + 1.6, 1.6, p[2] + .4], [p[0], p[1] + .15, p[2]]); }, pB);
await E(() => __RD._power('break', true));
for (let s = 0; s < 6; s++) {
  await W(1600);
  const r = await E(() => ({ lvl: __lvl(), info: __RD.info(), st: __cc.eco.S.hx.radio.on.break }));
  ok(r.st === s && r.info.playing.includes(s) && r.lvl > .004, `Sender ${s}: läuft, Pegel ${r.lvl.toFixed(4)}${r.info.song.break ? ' · ' + r.info.song.break : ''}`, r);
  if (s < 5) await E(() => __RD._next('break'));
}
await E(() => __RD._next('break'));   // wieder Sender 0
ok(await E(() => __cc.eco.S.hx.radio.on.break === 0), 'R nach Sender 5 → wieder Sender 0');

// ---------- Entfernung, Wand, Panorama ----------
const at = async (eye, look, ms = 900) => { await E(([e, l]) => __cam(e, l), [eye, look]); await W(ms); return E(() => ({ g: __RD.lvl.break, occ: __RD.ch.break?.occ, pan: __RD.ch.break?.pan.pan.value, lvl: __lvl() })); };
const near = await at([pB[0] + 1.5, 1.6, pB[2]], [pB[0], 1, pB[2]]);
const far = await at([pB[0] + 12, 1.6, pB[2] - 1], [pB[0], 1, pB[2]]);
ok(near.g > far.g * 4 && far.g > 0, `leiser mit Entfernung: 1,5 m ${near.g.toFixed(3)} → 12 m ${far.g.toFixed(3)}`, { near, far });
const left = await at([pB[0] + 2, 1.6, pB[2]], [pB[0] + 2, 1.6, pB[2] - 5]);   // Blick nach -z, Radio links
const right = await at([pB[0] + 2, 1.6, pB[2]], [pB[0] + 2, 1.6, pB[2] + 5]);
ok(left.pan < -.3 && right.pan > .3, `Richtung hörbar: links ${left.pan.toFixed(2)}, rechts ${right.pan.toFixed(2)}`, { left, right });
// hinter einer Wand: Strahl zur Wand suchen (erste Position mit Treffer)
const wall = await E(p => {
  const A = __cc, V = A.camera.position.constructor, R = ((0xffff) << 16) | 1;
  for (let ang = 0; ang < 6.28; ang += .26) for (const d of [3, 4.5, 6]) {
    const e = new V(p[0] + Math.cos(ang) * d, 1.6, p[2] + Math.sin(ang) * d), dir = new V(p[0], p[1] + .15, p[2]).sub(e), L = dir.length(); dir.normalize();
    const h = A.phys.ray(e, dir, L - .35, R, null, o => o !== __RD.rb); if (h && h.toi > .5 && A.phys.ray(e, new V(0, -1, 0), 2, R)?.toi < 1.7) return e.toArray();
  }
  return null;
}, pB);
if (ok(!!wall, 'Prüfpunkt hinter Wand/Möbel gefunden', wall)) {
  const w = await at(wall, [pB[0], 1, pB[2]], 1100);
  ok(w.occ < 1, `hinter Wand/Möbel gedämpft (occ ${w.occ}, Gain ${w.g.toFixed(3)})`, w);
}
await shot('radio_break');

// ---------- Lautstärke ----------
await at([pB[0] + 1.5, 1.6, pB[2]], [pB[0], 1, pB[2]], 300);
const vols = [];
for (let i = 0; i < 8; i++) { await E(() => __RD._vol('break', -1)); vols.push(await E(() => __cc.eco.S.hx.radio.vol.break)); }
await W(500); const quiet = await E(() => ({ g: __RD.lvl.break, playing: __RD.info().playing }));
ok(vols[vols.length - 1] === 0 && quiet.g === 0 && !quiet.playing.length, `leiser bis 0 % (${vols.join(' ')}) → nichts mehr erzeugt`, quiet);
for (let i = 0; i < 7; i++) await E(() => __RD._vol('break', 1));
await W(900); const v7 = await E(() => ({ v: __cc.eco.S.hx.radio.vol.break, g: __RD.lvl.break }));
ok(Math.abs(v7.v - .7) < 1e-9 && v7.g > 0, `lauter auf ${Math.round(v7.v * 100)} %`, v7);
await E(() => __RD._power('break', false)); await W(400);
ok(await E(() => __RD.info().playing.length === 0 && __cc.eco.S.hx.radio.on.break === -1), 'aus: Sender wird nicht mehr erzeugt');
await E(() => __RD._power('break', true)); await W(300);
ok(await E(() => __cc.eco.S.hx.radio.on.break === 0), 'wieder an: letzter Sender (0)');

// ---------- Kosten: Zeit je Takt ----------
const cost = await E(async () => {
  const bc = __RD.bc, f = bc.pump.bind(bc); let n = 0, ms = 0, bars = 0; const b0 = { ...bc.cur.map(c => c?.bar) };
  bc.pump = (s, a) => { const t = performance.now(), cur = bc.cur[s]?.bar; const r = f(s, a); ms += performance.now() - t; n++; if (bc.cur[s] && bc.cur[s].bar !== cur) bars++; return r; };
  for (const s of [3, 4, 5]) { __RD._next('break'); while (__cc.eco.S.hx.radio.on.break !== s) __RD._next('break'); await new Promise(r => setTimeout(r, 2500)); }
  bc.pump = f; return { n, ms, bars, per: ms / Math.max(1, bars) };
});
ok(cost.per < 3, `Kosten: ${cost.bars} Takte erzeugt, ${cost.per.toFixed(2)} ms je Takt (alle ${(cost.ms / cost.n).toFixed(3)} ms je Bild)`, cost);
await E(() => { while (__cc.eco.S.hx.radio.on.break !== 0) __RD._next('break'); });

// ---------- Mitnehmen ----------
await E(p => __cam([p[0] + 1.2, 1.6, p[2]], [p[0], p[1] + .1, p[2]]), pB);
await W(300);
const aim = await E(() => { const ia = __cc.interact; ia.aim?.(); return { t: ia.tStation?.()?.type, P: (() => { const P = { keys: [], title: '', sub: '' }; __RD._prompt(ia, P); return P; })() }; });
ok(aim.t === 'radio' && aim.P.keys.some(k => k[0] === 'LMB') && aim.P.keys.some(k => k[0] === 'E') && aim.P.keys.some(k => k[0] === 'R'), `Blick aufs Radio: ${aim.P.title} · ${aim.P.sub} · ${aim.P.keys.map(k => k[0] + ' ' + k[1]).join(' | ')}`, aim);
await E(() => __RD._primary(__cc.interact));
await W(700);
const carry = await E(() => ({ c: __RD.carry?.k, n: __cc.world.stations.filter(s => s.type === 'radio').length, g: __RD.lvl.break, view: !!__RD.carry?.view.parent }));
ok(carry.c === 'break' && carry.n === 1 && carry.view && carry.g > .2, `in der Hand: Radio aus der Welt, Musik läuft weiter (Gain ${carry.g.toFixed(2)})`, carry);
// freie, ebene Flächen suchen (Tisch/Regal und Boden) und darauf zielen
const spots = await E(() => {
  const A = __cc, V = A.camera.position.constructor, R = ((0xffff) << 16) | 1, res = { high: null, floor: null, bad: null }, home = __RD._home('break');
  for (let x = -14; x <= 14 && !(res.high && res.floor && res.bad); x += .5) for (let z = -10; z <= 10; z += .5) {
    const h = A.phys.ray(new V(x, 2.4, z), new V(0, -1, 0), 3, R); if (!h || h.normal.y < .9) continue;
    const p = h.point, eye = p.clone().add(new V(.35, 1.5, .25)), dir = p.clone().sub(eye), L = dir.length(); dir.normalize();
    const v = A.phys.ray(eye, dir, L + .2, R); if (!v || v.point.distanceTo(p) > .05) continue;   // so wie der Spieler darauf zielt
    const c = __RD.check(p, Math.atan2(eye.x - p.x, eye.z - p.z));
    if (c.ok && p.y > .5 && p.y < 1.4 && !res.high && Math.hypot(x - home[0], z - home[2]) > 3) res.high = p.toArray();
    if (c.ok && p.y < .1 && !res.floor && Math.hypot(x - 2, z - 9.5) < 6) res.floor = p.toArray();
    if (!c.ok && c.err === 'blocked' && !res.bad) res.bad = p.toArray();
  }
  return res;
});
ok(!!spots.high && !!spots.floor && !!spots.bad, `Plätze gefunden: Möbel ${JSON.stringify(spots.high?.map(v => +v.toFixed(2)))}, Boden ${JSON.stringify(spots.floor?.map(v => +v.toFixed(2)))}`, spots);
const aimAt = async p => { await E(q => __cam([q[0] + .35, q[1] + 1.5, q[2] + .25], [q[0], q[1], q[2]]), p); await W(250); return E(() => ({ ok: __RD.carry?.res.ok, err: __RD.carry?.res.err, pos: __RD.carry?.pos?.toArray(), vis: __RD.carry?.ghost.visible })); };
if (spots.bad) { const g = await aimAt(spots.bad); ok(g.vis && !g.ok, `Geisterbild rot auf belegtem Platz (${g.err})`, g); await E(() => __RD._primary(__cc.interact)); ok(await E(() => !!__RD.carry), 'Abstellen dort verweigert, Radio bleibt in der Hand'); }
if (spots.high) {
  const g = await aimAt(spots.high); ok(g.vis && g.ok, 'Geisterbild grün auf freiem Möbel', g);
  await shot('radio_carry');
  await E(() => __RD._key('KeyR')); await W(150);
  await E(() => __RD._primary(__cc.interact)); await W(400);
  const put = await E(() => ({ c: __RD.carry?.k || null, pos: __cc.eco.S.hx.radio.pos.break, st: __RD.rb?.obj.position.toArray(), n: __cc.world.stations.filter(s => s.type === 'radio').length, on: __cc.eco.S.hx.radio.on.break }));
  ok(!put.c && put.n === 2 && put.pos && Math.hypot(put.pos[0] - g.pos[0], put.pos[2] - g.pos[2]) < .01 && Math.abs(put.st[1] - g.pos[1]) < .01 && put.on === 0, `abgestellt bei ${put.pos?.map(v => v.toFixed(2)).join(', ')}, läuft weiter`, put);
  await E(q => __cam([q[0] + 1.2, q[1] + .9, q[2] + 1], [q[0], q[1] + .1, q[2]]), spots.high); await W(700); await shot('radio_moved');
  const g2 = await E(() => __RD.lvl.break); ok(g2 > .1, `Ton kommt jetzt vom neuen Platz (Gain ${g2.toFixed(2)})`);
  const hd = await E(() => __RD.heard); ok(hd > .3, `nah am Radio: Hintergrundmusik weicht (heard ${hd?.toFixed(2)})`);
}
// Boden + RMB zurück
await E(p => __cam([p[0] + 1.2, 1.6, p[2] + 1], [p[0], p[1] + .1, p[2]]), (await E(() => __RD.rb.obj.position.toArray())));
await W(250); await E(() => { __cc.interact.aim?.(); __RD._primary(__cc.interact); }); await W(200);
if (spots.floor) { const g = await aimAt(spots.floor); ok(g.ok, 'Boden in der Halle: Abstellen erlaubt', g); }
await E(() => __RD._secondary()); await W(300);
const back = await E(() => ({ c: __RD.carry?.k || null, st: __RD.rb?.obj.position.toArray(), pos: __cc.eco.S.hx.radio.pos.break }));
ok(!back.c && back.st && Math.hypot(back.st[0] - back.pos[0], back.st[2] - back.pos[2]) < .01, 'RMB: Radio zurück auf den letzten Platz', back);

// ---------- Speichern / Laden ----------
await E(() => { __RD._vol('break', -1); __RD._next('break'); __RD._next('break'); __RD._power('office', true); __RD._next('office'); __RD._next('office'); __RD._next('office'); });
const before = await E(() => JSON.parse(JSON.stringify({ on: __cc.eco.S.hx.radio.on, vol: __cc.eco.S.hx.radio.vol, pos: __cc.eco.S.hx.radio.pos })));
const sl = await E(() => { const a = __cc.save('radio'), b = __cc.load('radio'); return { a, b }; });
await W(800);
const after = await E(() => ({ on: __cc.eco.S.hx.radio.on, vol: __cc.eco.S.hx.radio.vol, pos: __cc.eco.S.hx.radio.pos, st: __RD.rb?.obj.position.toArray(), n: __cc.world.stations.filter(s => s.type === 'radio').length }));
ok(sl.a && sl.b && JSON.stringify(before.on) === JSON.stringify(after.on) && JSON.stringify(before.vol) === JSON.stringify(after.vol) && after.n === 2
  && Math.hypot(after.st[0] - before.pos.break[0], after.st[2] - before.pos.break[2]) < .01, `Speichern/Laden: Platz, Sender (${after.on.break}/${after.on.office}), Lautstärke bleiben`, { before, after });
// Laden während man es trägt → Radio am gespeicherten Platz, Hand leer
await E(() => { __cam(__RD.rb.obj.position.clone().add(new __cc.camera.position.constructor(1, 1.4, .5)).toArray(), __RD.rb.obj.position.toArray()); });
await W(200); await E(() => { __cc.interact.aim?.(); __RD._primary(__cc.interact); });
const mid = await E(() => { const c = __RD.carry?.k; __cc.load('radio'); return { c, after: __RD.carry?.k || null, n: __cc.world.stations.filter(s => s.type === 'radio').length }; });
await W(300);
ok(mid.c === 'break' && !mid.after && (await E(() => __cc.world.stations.filter(s => s.type === 'radio').length)) === 2, 'Laden mit Radio in der Hand: Radio steht wieder', mid);
// alter Spielstand ohne vol/pos/sel, Sender 0–2
await E(() => { const R = __cc.eco.S.hx.radio; delete R.vol; delete R.pos; delete R.sel; R.on = { break: 2, office: -1 }; __cc.refresh(); });
await W(400);
const old = await E(() => ({ st: __RD.rb?.obj.position.toArray(), home: __cc.world.spots.spot_radio_break?.p.toArray(), on: __cc.eco.S.hx.radio.on.break, P: (() => { const P = { keys: [] }; __RD._prompt({ tStation: () => __RD.rb, handCount: () => 0 }, P); return P.sub; })() }));
ok(old.st && old.home && Math.hypot(old.st[0] - old.home[0], old.st[2] - old.home[2]) < .01 && old.on === 2 && /50|60/.test(old.P), `alter Spielstand: Radio am Ausgangsplatz, Lautstärke Standard (${old.P})`, old);

// ---------- weit weg / Menü: nichts erzeugt ----------
await E(() => __cam([14, 1.6, -10], [15, 1.6, -10])); await W(800);
ok(await E(() => __RD.info().playing.length === 0), 'weit weg: kein Sender wird erzeugt');
ok(await E(() => __RD.heard === 0), 'weit weg: Hintergrundmusik wieder normal');
await browser.close(); srv.close();
console.log(fails ? `RADIO FAIL (${fails})` : 'RADIO OK'); process.exit(fails ? 1 : 0);
