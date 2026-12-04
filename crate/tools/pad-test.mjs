// Controller-Steuerung (gamepad.js) mit simuliertem Controller (app.pad.fake): Laufen/Umschauen, Knöpfe → Tasten/Maus, LB-Belegung,
// Gabelstapler-Tasten, Laptop (Ansicht/Reiter/B), Pause + Zeiger-Klick, Steuerkreuz-Sprung, Regler, Symbole (Xbox/PS), Handbuch, zurück auf Maus.
//   node crate/tools/pad-test.mjs [ausgabeordner]   → Bilder, endet mit PAD OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-pad'); fs.mkdirSync(out, { recursive: true });
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1320, height: 860 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text()); } });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
const snap = async n => { const p = path.join(out, n + '.png'); await page.screenshot({ path: p }); console.log('📷 ' + p); };
const XBOX = 'Xbox Wireless Controller (STANDARD GAMEPAD Vendor: 045e Product: 0b13)', PS = 'DualSense Wireless Controller (STANDARD GAMEPAD Vendor: 054c Product: 0ce6)';
const BTN = ['fA', 'fB', 'fX', 'fY', 'LB', 'RB', 'LT', 'RT', 'VIEW', 'MENU', 'L3', 'R3', 'DU', 'DD', 'DL', 'DR', 'HOME'];
// Zustand setzen: b = gedrückte Knöpfe, ax = [lx, ly, rx, ry]
const pad = (b = [], ax = [0, 0, 0, 0], id = XBOX) => E(([b, ax, id, BTN]) => { __cc.pad.fake = { id, buttons: BTN.map(n => b.includes(n) ? 1 : 0), axes: ax }; }, [b, ax, id, BTN]);
const tap = async (b, hold = 120) => { await pad(b); await W(hold); await pad([]); await W(120); };

await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => document.fonts.ready);
await E(() => { const A = __cc; A.settings.intro = false; A.settings.hints = false; A.newGame(); A.tut?.skip?.(); A.ui.play(); A.pause(false); });
await W(500);
// Ereignisse mitschreiben (nur die vom Controller erzeugten)
await E(() => { window.__ev = []; for (const t of ['keydown', 'keyup']) addEventListener(t, e => { if (!e.isTrusted) __ev.push(t + ':' + e.code); }, true);
  for (const t of ['mousedown', 'mouseup']) addEventListener(t, e => { if (!e.isTrusted) __ev.push(t + ':' + e.button); }, true); });
const evs = () => E(() => __ev.splice(0));

// ---------- Aktivieren ----------
await pad([]); await W(150);
ok(await E(() => !document.body.classList.contains('pad')), 'Controller ohne Eingabe: Maus-Modus bleibt');
await tap(['fA']);
let s = await E(() => ({ on: document.body.classList.contains('pad'), lock: __cc.player.locked, ulock: __cc.ui.locked, mode: __cc.ui.mode }));
ok(s.on && s.lock && s.ulock && s.mode === 'play', 'Knopf gedrückt: Controller aktiv, Maussperre vorgetäuscht ' + JSON.stringify(s));
let ev = await evs(); ok(ev.includes('keydown:KeyE') && ev.includes('keyup:KeyE'), 'A = E (drücken + loslassen) ' + ev.join(','));

// ---------- Laufen / Umschauen ----------
const pos = () => E(() => ({ x: __cc.player.pos.x, z: __cc.player.pos.z, yaw: __cc.player.yaw, pitch: __cc.player.pitch }));
const walk = async (ax, ms = 700) => { await E(() => { const sp = __cc.world.spawnPose(); __cc.player.spawn(sp.p, sp.yaw); }); await W(100); const a = await pos(); await pad([], ax); await W(ms); await pad([]); await W(150); const b = await pos(); return { d: Math.hypot(b.x - a.x, b.z - a.z), a, b }; };
let full = await walk([0, -1, 0, 0], 300);   // kurz: ab ~1,2 m vor dem Startpunkt steht etwas im Weg
let half = await walk([0, -.5, 0, 0], 300);
ok(full.d > .6, `linker Stick voll: läuft ${full.d.toFixed(2)} m`);
ok(half.d > .15 && half.d < full.d * .8, `halber Ausschlag: langsamer (${half.d.toFixed(2)} m)`);
const dir = Math.atan2(-(full.b.x - full.a.x), -(full.b.z - full.a.z)); ok(Math.abs(Math.atan2(Math.sin(dir - full.a.yaw), Math.cos(dir - full.a.yaw))) < .35, 'läuft in Blickrichtung');
let dead = await walk([.1, .1, 0, 0], 400); ok(dead.d < .02, 'Totzone: kleiner Ausschlag bewegt nicht');
let y0 = await pos(); await pad([], [0, 0, 1, 0]); await W(400); await pad([]); await W(100); let y1 = await pos();
ok(y1.yaw < y0.yaw - .3, `rechter Stick rechts: dreht nach rechts (${(y0.yaw - y1.yaw).toFixed(2)} rad)`);
await pad([], [0, 0, 0, -1]); await W(250); await pad([]); await W(100); let y2 = await pos(); ok(y2.pitch > y1.pitch + .1, 'rechter Stick hoch: schaut nach oben');
await E(() => { __cc.settings.padInvert = true; }); await pad([], [0, 0, 0, -1]); await W(250); await pad([]); await W(100); let y3 = await pos();
ok(y3.pitch < y2.pitch - .1, 'Y-Achse umgekehrt: schaut nach unten'); await E(() => { __cc.settings.padInvert = false; __cc.player.pitch = 0; });
// Rennen: L3, gilt bis Stick los
await pad(['L3'], [0, -1, 0, 0]); await W(80); await pad([], [0, -1, 0, 0]); await W(150);
ok(await E(() => !!__cc.player.axis?.run), 'L3: rennt'); await pad([]); await W(150); ok(await E(() => !__cc.player.axis?.run), 'Stick los: Rennen endet');

// ---------- Knöpfe ----------
await evs();
await pad(['RT']); await W(150); ok(await E(() => __cc.interact.lmb), 'RT gehalten = linke Maus gehalten'); await pad([]); await W(120); ok(await E(() => !__cc.interact.lmb), 'RT los = Maus los');
await pad(['LT']); await W(150); ok(await E(() => __cc.interact.rmb), 'LT = rechte Maus'); await pad([]); await W(120);
ev = await evs(); ok(ev.join() === 'mousedown:0,mouseup:0,mousedown:2,mouseup:2', 'Maus-Ereignisse ' + ev.join(','));
for (const [b, code] of [['fB', 'KeyG'], ['fX', 'KeyT'], ['fY', 'KeyQ'], ['RB', 'Space'], ['DU', 'KeyR'], ['DD', 'KeyF'], ['DL', 'KeyB'], ['DR', 'KeyH']]) {
  await tap([b], 80); ev = await evs(); ok(ev.includes('keydown:' + code), `${b} = ${code}`);
}
// R3 = Knien an/aus (vorher nur solange gehalten – mit gedrücktem Stick umschauen ist mühsam)
await tap(['R3'], 80); ok(await E(() => __cc.player.keys.KeyC === true), 'R3 antippen: kniet (C bleibt gedrückt)');
await W(300); ok(await E(() => __cc.player.keys.KeyC === true), 'kniet weiter ohne Halten');
await tap(['R3'], 80); ok(await E(() => !__cc.player.keys.KeyC), 'R3 nochmal: steht auf');
await tap(['R3'], 80); await tap(['RB'], 80); ok(await E(() => !__cc.player.keys.KeyC), 'Springen (RB) beendet das Knien');
await evs();
// LB = zweite Belegung
for (const [b, code] of [['fA', 'KeyL'], ['fB', 'KeyK'], ['fX', 'KeyM'], ['DU', 'KeyN']]) {
  await pad(['LB']); await W(60); await pad(['LB', b]); await W(80); await pad(['LB']); await W(60); await pad([]); await W(80);
  ev = await evs(); ok(ev.includes('keydown:' + code) && ev.includes('keyup:' + code) && !ev.includes('keydown:' + { fA: 'KeyE', fB: 'KeyG', fX: 'KeyT', DU: 'KeyR' }[b]), `LB + ${b} = ${code}`);
}
// Y mit LB = V (ansehen) – nur wenn etwas in der Hand ist, sonst bleibt alles ruhig
await pad(['LB']); await W(60); await pad(['LB', 'fY']); await W(80); await pad([]); await W(150); ev = await evs(); ok(ev.includes('keydown:KeyV'), 'LB + Y = V');
await E(() => __cc.hands?.exit?.());

// ---------- Hinweis-Symbole ----------
const caps = await E(async () => { const m = await import('./js/gamepad.js'); return { e: m.padCap('E'), l: m.padCap('L'), lmb: m.padCap('LMB'), x: m.padCap('Z') }; });
ok(/pg-fA/.test(caps.e) && /pg-xbox/.test(caps.e) && />A</.test(caps.e), 'Hinweis E → A-Knopf (Xbox)');
ok(/LB/.test(caps.l) && /pg-fA/.test(caps.l), 'Hinweis L → LB + A'); ok(/RT/.test(caps.lmb), 'Hinweis LMB → RT'); ok(caps.x === null, 'unbekannte Taste → Tastenkappe');
await E(() => { __cc.player.yaw = 0; }); await W(300); await snap('01-hud');
s = await E(() => ({ obj: document.querySelector('#hud .h-obj')?.hidden === false, g: !!document.querySelector('#hud .h-obj .pgc'), txt: document.querySelector('#hud .h-obj .ob-s')?.textContent }));
ok(!s.obj || s.g, 'Tutorial-Hinweis: Tasten als Controller-Symbole ' + JSON.stringify(s));
const tx = await E(async () => { const m = await import('./js/gamepad.js'); return [m.padText('Press E at the desk – or Tab anywhere'), m.padText('<b title="Press E">x</b>'), m.padText('Plan B and a Tabelle')]; });
ok(/pg-fA/.test(tx[0]) && /⧉/.test(tx[0]) && !/Press E/.test(tx[0]), 'Fließtext: „Press E … Tab“ → Symbole');
ok(tx[1] === '<b title="Press E">x</b>', 'Attribute bleiben unberührt'); ok(tx[2] === 'Plan B and a Tabelle', 'keine Fehltreffer (Plan B, Tabelle)');

// ---------- Gabelstapler: Stick → W/A/S/D ----------
await E(() => { __cc.player._rideBak = __cc.player.ride; __cc.player.ride = () => {}; });
await pad([], [0, -1, 0, 0]); await W(120); let k = await E(() => ({ ...__cc.player.keys }));
ok(k.KeyW && !k.KeyS && !k.KeyA, 'im Fahrzeug: Stick vor = W');
await pad([], [-1, 0, 0, 0]); await W(120); k = await E(() => ({ ...__cc.player.keys })); ok(k.KeyA && !k.KeyW, 'Stick links = A');
await pad([]); await W(120); k = await E(() => ({ ...__cc.player.keys })); ok(!k.KeyW && !k.KeyA && !k.KeyD && !k.KeyS, 'Stick los: Fahrtasten los');
await E(() => { __cc.player.ride = __cc.player._rideBak || null; });
// echter Gabelstapler: halber Stick = langsam (stufenlos statt W an/aus), Stick seitlich = Lenkung anteilig
const fk = await E(async () => {
  const A = __cc, VH = A.vehicles; A.eco.S.money = 1e6; A.eco.S.xp = 1e7; for (const u of ['cart', 'jack', 'forklift']) A.eco.buyUpgrade(u); A.refresh?.();
  await new Promise(r => setTimeout(r, 400)); const V = VH.V.forklift; if (!V) return null;
  A.player.spawn(V.pos.clone().add({ x: 0, y: 0, z: 1.6 }), 0); await new Promise(r => setTimeout(r, 100));
  return { in: VH.enter(V) };
});
if (fk?.in) {
  await pad([], [0, -.45, 0, 0]); await W(1800); const vHalf = await E(() => __cc.vehicles.V.forklift.v);
  await pad([], [0, 0, 0, 0]); await W(1600);
  await pad([], [.4, 0, 0, 0]); await W(500); const stH = await E(() => __cc.vehicles.V.forklift.steer);
  await pad([], [1, 0, 0, 0]); await W(900); const stF = await E(() => __cc.vehicles.V.forklift.steer);
  await pad([]); await W(300);
  ok(vHalf > .5 && vHalf < 1.95, `Stapler: halber Stick fährt langsam (${vHalf.toFixed(2)} m/s, voll bis 3,6)`);
  ok(Math.abs(stH) > .05 && Math.abs(stH) < Math.abs(stF) * .8, `Stapler: Lenkung anteilig (${stH.toFixed(2)} / ${stF.toFixed(2)})`);
  await E(() => __cc.vehicles.exit()); await W(200);
} else ok(false, 'Stapler zum Testen gekauft/eingestiegen ' + JSON.stringify(fk));

// ---------- Laptop ----------
await tap(['VIEW']); await W(500);
s = await E(() => ({ mode: __cc.ui.mode, cur: document.getElementById('padcur').classList.contains('on'), tab: __cc.ui.tab }));
ok(s.mode === 'laptop' && s.cur, 'Ansicht = Laptop auf, Zeiger sichtbar ' + JSON.stringify(s));
await E(() => __cc.ui.tour?.skip?.());
const t0 = s.tab; await tap(['RB']); await W(200); let t1 = await E(() => __cc.ui.tab); ok(t1 !== t0, `RB: nächster Reiter (${t0} → ${t1})`);
await tap(['LB']); await W(200); ok(await E(() => __cc.ui.tab) === t0, 'LB: zurück');
// Zeiger auf den Großhandel-Reiter fahren und klicken
const tgt = await E(() => { const b = document.querySelector('#laptop .lt-tabs [data-tab="shop"]').getBoundingClientRect(); return { x: b.left + b.width / 2, y: b.top + b.height / 2 }; });
await E(t => { __cc.pad.cur.x = t.x - 220; __cc.pad.cur.y = t.y; }, tgt);
await pad([], [1, 0, 0, 0]); await page.waitForFunction(x => __cc.pad.cur.x >= x - 6, tgt.x, { timeout: 3000 }).catch(() => {}); await pad([]); await W(60);
await E(t => { __cc.pad.cur.x = t.x; __cc.pad.cur.y = t.y; }, tgt);   // genau treffen (Stick-Weg ist nur grob)
await W(80); ok(await E(() => !!document.querySelector('#laptop .pad-hov')), 'Zeiger über Knopf: hervorgehoben');
await tap(['fA']); await W(250); ok(await E(() => __cc.ui.tab) === 'shop', 'A klickt den Reiter unter dem Zeiger');
await snap('02-laptop');
// Steuerkreuz springt zum nächsten Knopf
const c0 = await E(() => ({ ...__cc.pad.cur })); await tap(['DD']); const c1 = await E(() => ({ ...__cc.pad.cur }));
ok(c1.y > c0.y + 10, `Steuerkreuz ↓: Zeiger springt zum nächsten Knopf (${Math.round(c0.y)} → ${Math.round(c1.y)})`);
// Steuerkreuz gehalten: wiederholt (lange Listen)
let jumps = 0; await E(() => { window.__j = 0; const f = __cc.pad.dpad.bind(__cc.pad); __cc.pad.dpad = (x, y) => { __j++; f(x, y); }; });
await pad(['DD']); await W(1000); await pad([]); await W(100); jumps = await E(() => { const n = __j; delete __cc.pad.dpad; return n; });
ok(jumps >= 4 && jumps <= 9, `↓ 1 s gehalten: ${jumps} Schritte (wiederholt nach 0,42 s)`);
await tap(['DU']);
// Bildschirmtastatur im Suchfeld
const at = async sel => { const b = await E(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, sel);
  if (b) await E(b => { __cc.pad.cur.x = b.x; __cc.pad.cur.y = b.y; }, b); await W(50); return !!b; };
ok(await at('#shopQ'), 'Suchfeld gefunden'); await tap(['fA']); await W(150);
ok(await E(() => document.getElementById('padosk').classList.contains('on')), 'A auf Textfeld: Bildschirmtastatur offen');
for (const ch of ['v', 'e', 'x', 'q']) { await at(`#padosk [data-k="${ch}"]`); await tap(['fA'], 60); }
await tap(['fX'], 60);
s = await E(() => ({ v: document.getElementById('shopQ')?.value, q: __cc.ui.shopQ, shown: document.querySelector('#padosk .ok-v').textContent }));
ok(s.v === 'vex' && s.q === 'vex' && s.shown.startsWith('vex'), 'getippt „vexq“, X löscht → Suche „vex“ ' + JSON.stringify(s));
await snap('02b-osk');
await tap(['MENU']); await W(150);
ok(await E(() => !document.getElementById('padosk').classList.contains('on') && __cc.ui.mode === 'laptop'), 'Menü-Knopf: Tastatur fertig, Laptop bleibt offen');
await E(() => { const q = document.getElementById('shopQ'); q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); });
await tap(['fB']); await W(400); ok(await E(() => __cc.ui.mode) === 'play', 'B schließt den Laptop');

// ---------- Pause, Einstellungen, Handbuch ----------
await tap(['MENU']); await W(300); ok(await E(() => __cc.ui.mode) === 'pause', 'Menü-Knopf = Pause');
const go = async sel => { const b = await E(sel => { const e = document.querySelector(sel); if (!e) return null; const r = e.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; }, sel);
  if (!b) return false; await E(b => { __cc.pad.cur.x = b.x; __cc.pad.cur.y = b.y; }, b); await W(60); await tap(['fA']); await W(250); return true; };
ok(await go('[data-act="page"][data-p="settings"]'), 'Einstellungen-Knopf gefunden');
s = await E(() => ({ sens: !!document.querySelector('input[data-set="padSens"]'), seg: document.querySelectorAll('[data-act="padSet"]').length }));
ok(s.sens && s.seg === 4, 'Einstellungen: Controller-Empfindlichkeit, Y-Achse, Vibration');
// Regler mit dem Steuerkreuz
await E(() => { const r = document.querySelector('input[data-set="padSens"]'); r.scrollIntoView({ block: 'center' }); }); await W(100);
await go('input[data-set="padSens"]'); const v0 = await E(() => __cc.settings.padSens);
await tap(['DR']); await tap(['DR']); const v1 = await E(() => __cc.settings.padSens);
ok(v1 > v0, `Steuerkreuz → auf dem Regler: Wert steigt (${v0} → ${v1})`);
await tap(['fB']); await W(100);
await go('[data-act="padSet"][data-k="padRumble"][data-v="0"]'); ok(await E(() => __cc.settings.padRumble === false), 'Vibration aus per Klick');
await go('[data-act="padSet"][data-k="padRumble"][data-v="1"]'); ok(await E(() => __cc.settings.padRumble === true && !!__cc.pad.lastRumble), 'Vibration an (Probe-Rumpeln)');
await snap('03-settings');
ok(await go('[data-act="page"][data-p="manual"]'), 'Handbuch geöffnet');
s = await E(() => ({ n: document.querySelectorAll('.pad-keys tr').length, g: document.querySelectorAll('.pad-keys .pg').length, kb: document.querySelectorAll('.man-body table.keys:not(.pad-keys) .pg').length }));
ok(s.n >= 25 && s.g >= 25 && s.kb === 0, 'Handbuch: Controller-Tabellen mit Symbolen, Tastatur-Tabelle bleibt Tastatur ' + JSON.stringify(s));
await E(() => document.querySelector('.pad-keys')?.scrollIntoView()); await W(150); await snap('04-manual-xbox');
// PlayStation-Symbole
await pad(['DD'], [0, 0, 0, 0], PS); await W(100); await pad([], [0, 0, 0, 0], PS); await W(100);
await E(() => { __cc.ui.manSec = 'keys'; __cc.ui.renderPage?.(); }); await W(150);
const ps = await E(async () => (await import('./js/gamepad.js')).padCap('E'));
ok(/pg-ps/.test(ps) && /✕/.test(ps), 'DualSense: Hinweis E → ✕');
await E(() => document.querySelector('.pad-keys')?.scrollIntoView()); await W(150); await snap('05-manual-ps');
// zurück ins Spiel mit dem Menü-Knopf (Seite zu, dann weiter)
await tap(['MENU']); await W(500); if (await E(() => __cc.ui.mode) === 'pause') { await tap(['MENU']); await W(500); }
ok(await E(() => __cc.ui.mode) === 'play', 'Menü-Knopf: Seite zu / weiterspielen');

// ---------- zurück auf Maus ----------
await pad([], [0, 0, 0, 0], XBOX); await tap(['fA']); await W(100);
for (let i = 0; i < 6; i++) { await page.mouse.move(200 + i * 60, 300 + i * 20); await W(20); }
await W(150);
s = await E(() => ({ on: document.body.classList.contains('pad'), lock: __cc.player.locked, cap: document.querySelector('.h-prompt .pg') ? 1 : 0 }));
ok(!s.on && !s.lock, 'Maus bewegt: Controller-Modus aus, keine vorgetäuschte Sperre ' + JSON.stringify(s));
ok(await E(async () => (await import('./js/gamepad.js')).padCap('E') === null), 'Hinweise wieder als Tasten');
await pad([]); await W(100);
ok(fails === 0, 'keine Fehler'); console.log(fails ? 'PAD FAIL' : 'PAD OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
