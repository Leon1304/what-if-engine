// Crate & Caliber – Start, Spielschleife, Ereignisse, Speichern/Laden.
// app (global als window.__cc für Tests) bündelt alles: renderer, scene, camera, phys, world, items, cases, stations, eco, player, interact, ui, audio, fx, t.
// Schnittstelle für ui.js: app.acceptOffer(id) · app.order(cart) · app.buyUpgrade(id) · app.dispatchTruck(i) · app.save(slot) · app.load(slot) · app.newGame()
//   app.pause(bool) · app.settings (sens, vol, quality, lang) · app.applySettings() · app.events(name, data) (Tutorial/Statistik hängen sich hier ein)
import * as THREE from 'three';
import * as A from './assets.js';
import { Physics } from './physics.js';
import { World } from './world.js';
import { Items } from './items.js';
import { Cases } from './cases.js';
import { Stations } from './stations.js';
import { Player } from './player.js';
import { Interact } from './interact.js';
import { Economy } from './economy.js';
import { FX } from './fx.js';
import { t, setLang, getLang } from './i18n.js';
import * as SAVE from './save.js';
import { UI } from './ui.js';
import { Audio } from './audio.js';
import { SAVE_VERSION } from './data.js';
import { Zones } from './zones.js';
import { Vehicles } from './vehicles.js';
import { Automation } from './automation.js';
import { Staff } from './staff.js';
import { Tote } from './tote.js';
import { Icons } from './icons.js';
import { Post, GFX_DEF } from './post.js';
import { LightPool } from './lightpool.js';
import { Batch } from './batch.js';
import { Light } from './light.js';
import { GI } from './gi.js';
import { Life } from './life.js';
import { Cine } from './cine.js';
import { Lab } from './lab.js';
import { Shop } from './shop.js';
import { Police } from './police.js';
import { Outdoor } from './outdoor.js';
import { Laptop3D, Clipboard } from './laptop3d.js';
import { Hands } from './hands.js';
import { Weather } from './weather.js';
import { Surface } from './surface.js';
import { Bulk } from './bulk.js';
import { Secret } from './secret.js';
import { Coop } from './coop.js';

const app = window.__cc = { t, setLang, getLang, paused: true, time: 0, listeners: [], modules: [], hooks: [] };
// Erweiterungs-Module (zones, vehicles, automation, staff …): app.use(mod) mit optional
//   name · init(app) · refresh() (nach Kauf/Laden: aufstellen) · update(dt) · save() → JSON · load(d) · clear() (vor neuem Spiel/Laden)
// Interaktions-Haken: app.hooks.push({ primary(ia), secondary(ia), use(ia), key(code, ia), prompt(ia, P), block(ia) }) – Rückgabe true = erledigt
app.use = m => { app.modules.push(m); m.init?.(app); return m; };
app.refresh = () => { app.stations.refresh(); for (const m of app.modules) m.refresh?.(); app.warmShaders?.(); };
// alle Shader im Hintergrund vorübersetzen (nach Laden/Ausbau/Qualität; nachgeladene Modelle kommen etwas später → zweiter Durchgang)
app.warmShaders = () => { if (!app.lightPool) return; app.lightPool.warm(); clearTimeout(app._warmT); app._warmT = setTimeout(() => app.lightPool.warm(), 2500); };
app.settings = Object.assign({ sens: 1, vol: .8, music: .4, quality: 'high', fov: 72 }, SAVE.loadSettings());
// Grafik-Schalter (post, rays, life, intro, camBob, dayCycle): eigene Wahl, sonst Standard der Qualitätsstufe
app.gfx = k => app.settings[k] ?? GFX_DEF[app.settings.quality]?.[k] ?? true;

// ---------- Renderer ----------
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = .92; renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(app.settings.fov, innerWidth / innerHeight, .1, 600);   // near 0,1 (vorher 0,03): 3,3× Tiefengenauigkeit gegen flackernde Wandschriften; nächstes Teil (MG in der Hand) 0,18 m
scene.add(camera);
Object.assign(app, { renderer, scene, camera });
app.post = new Post(app);
app.applySettings = () => {
  camera.fov = app.settings.fov; camera.updateProjectionMatrix();
  if (app.player) app.player.sens = app.settings.sens;
  renderer.setPixelRatio(app.settings.quality === 'low' ? 1 : Math.min(devicePixelRatio, app.settings.quality === 'high' ? 1.5 : 1.25));
  renderer.shadowMap.enabled = app.settings.quality !== 'low';
  if (app.world?.sun) { const s = app.settings.quality === 'high' ? 4096 : 2048; if (app.world.sun.shadow.mapSize.x !== s) { app.world.sun.shadow.mapSize.set(s, s); app.world.sun.shadow.map?.dispose(); app.world.sun.shadow.map = null; } }
  app.audio?.setVolume(app.settings.vol, app.settings.music);
  app.post.setup(); for (const m of app.modules) m.applySettings?.(); SAVE.saveSettings(app.settings);
  app.warmShaders?.();   // Qualität ändert die Lichterzahl (lightpool POOL) → Shader gleich mit übersetzen
};
addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); app.post.setSize(innerWidth, innerHeight); });

// ---------- Ereignisse (Tutorial, Statistik, UI) ----------
app.events = (name, data) => { for (const f of app.listeners) try { f(name, data); } catch (e) { console.error(e); } };
app.on = f => app.listeners.push(f);

// ---------- Aktionen für die Oberfläche ----------
app.freePack = () => {
  // freier Packplatz = keine offene/versiegelte Kiste auf dessen Fläche
  for (let i = 0; i < app.stations.packs.length; i++) {
    const st = app.stations.packs[i], m = app.world.markWorld(st, 'm_case');
    const busy = app.cases.all().some(C => C.state === 'world' && !C.carried && C.obj.position.distanceTo(m.p) < .9)
      || app.eco.contracts().some(c => c.station === i && c.status === 'open');   // offener Auftrag gehört noch zu diesem Platz
    if (!busy) return i;
  }
  return -1;
};
app.acceptOffer = id => {
  const i = app.freePack(); if (i < 0) return { ok: false, err: 'noStation' };
  const r = app.eco.accept(id, i); if (!r.ok) return r;
  const st = app.stations.packs[i], m = app.world.markWorld(st, 'm_case');
  app.cases.create(r.contract.id, m.p.clone().add(new THREE.Vector3(0, .02, .14).applyQuaternion(m.q)), m.q.clone());   // etwas nach vorn: Deckel schwingt frei
  app.audio?.play('ui_ok'); app.events('accept', { contract: r.contract }); return r;
};
app.order = cart => { const r = app.eco.order(cart); if (r.ok) { app.audio?.play('cash_out'); app.events('order', r.order); } return r; };
app.buyUpgrade = id => { const r = app.eco.buyUpgrade(id); if (r.ok) { app.refresh(); app.audio?.play('upgrade'); app.events('upgrade', { id }); } return r; };
app.dispatchTruck = i => { const T = app.stations.trucks[i]; return T ? app.stations.dispatch(T) : { ok: false }; };
app.cancelContract = cid => { const C = app.cases.ofContract(cid); if (C && C.sealed) return { ok: false, err: 'sealed' };
  if (C) { for (const it of app.cases.itemsIn(C)) it.body?.wakeUp(); app.cases.remove(C); } return app.eco.cancel(cid); };   // Ware bleibt liegen

// ---------- Spielstand ----------
// raw = für Koop-Gäste (Hände/getragene Kisten wie sie sind); sonst räumt coop.saveFix Gast-Hände für den Spielstand auf
function snapshot(raw = false) {
  const d = { v: SAVE_VERSION, at: Date.now(), eco: app.eco.S, items: app.modules.reduce((l, m) => m.saveItems ? m.saveItems(l) : l, app.items.save()), cases: app.cases.save(), st: app.stations.save(), mods: Object.fromEntries(app.modules.filter(m => m.name && m.save).map(m => [m.name, m.save()])),
    player: { p: app.player.pos.toArray().map(v => +v.toFixed(3)), yaw: +app.player.yaw.toFixed(3) } };
  if (!raw) for (const m of app.modules) m.saveFix?.(d);
  return d;
}
// app.coopLock: Welt stammt von einem Koop-Host (Gast) → nie speichern, bis ein eigener Stand geladen/neu begonnen ist
app.save = (slot = app.slot || 'auto') => { if (!app.eco || app.coopLock) return false; const ok = SAVE.write(slot, snapshot()); if (ok) app.slot = slot; app.events('saved', { slot }); return ok; };
app.exportSave = () => SAVE.download(snapshot());
function restore(d) {
  app.eco = new Economy(d?.eco);
  app.refresh();
  if (!d) return;
  const handIds = [];
  for (const s of d.items || []) {
    const it = app.items.create(s.key, s.mods || [], s.id), p = new THREE.Vector3().fromArray(s.p), q = new THREE.Quaternion().fromArray(s.q);
    if (s.s === 'free') app.items.free(it, p, q, { sleep: true });
    else if (s.s === 'mount' || s.s === 'display') app.items.fixed(it, p, q, s.s, s.ref);
    else if (s.s === 'hand') { app.items.stash(it, 'hand'); it.side = s.h || 0; handIds.push(it); }
    else app.items.remove(it);
  }
  for (const c of d.cases || []) {
    if (!app.eco.contract(c.cid)) continue;
    const p = new THREE.Vector3().fromArray(c.p), q = new THREE.Quaternion().fromArray(c.q);
    if (c.carried) { p.copy(new THREE.Vector3().fromArray(d.player?.p || [0, 0, 0])).add(new THREE.Vector3(.8, .1, 0)); q.identity(); }
    app.cases.create(c.cid, p, q, { id: c.id, sealed: c.sealed, contents: c.contents });
  }
  app.stations.load(d.st);
  for (const m of app.modules) if (m.name) m.load?.(d.mods?.[m.name]);
  app.stations.rehang();   // Waffen an die Haken der Lochwand (alte Stände: Schraubstock → Haken 0)
  app.interact.hand = handIds; app.interact._view();
  if (d.player) app.player.spawn(new THREE.Vector3().fromArray(d.player.p), d.player.yaw);
}
function clearWorld() {
  // Module zuerst (Fahrzeuge koppeln Lasten ab, Personal legt ab), solange alle Körper noch existieren
  for (const m of app.modules) { try { m.clear?.(); } catch (e) { console.error('[clear ' + m.name + ']', e); } }
  for (const it of [...app.items.map.values()]) app.items.remove(it);
  for (const C of app.cases.all()) app.cases.remove(C);
  app.interact.hand = []; app.interact.carry = null; app.interact._view();
  app.stations.reset();
}
app.newGame = () => {
  app.coopLock = false; clearWorld(); restore(null);
  const sp = app.world.spawnPose(); app.player.spawn(sp.p, sp.yaw); app.slot = 'auto';
  app.events('newGame'); app.save('auto');
};
app.load = slot => { const d = SAVE.read(slot); if (!d) return false; app.coopLock = false; clearWorld(); restore(d); app.slot = slot; app.events('loaded', { slot }); return true; };
app.importSave = async file => { const d = await SAVE.fromFile(file); if (!d) return false; app.coopLock = false; clearWorld(); restore(d); app.slot = 'auto'; app.save('auto'); app.events('imported'); return true; };
// Koop (coop.js): Stand des Hosts an Gäste geben / beim Gast übernehmen (ohne Speichern)
app.snapshot = () => snapshot(true);
app.applySnapshot = d => { clearWorld(); restore(SAVE.migrate(d)); };
app.hasSave = slot => !!SAVE.read(slot);
app.pause = p => { app.paused = p; if (p) app.player?.unlock(); };

// ---------- Ereignisse der Wirtschaft ----------
function onEco(ev) {
  if (ev.type === 'delivery') { if (app.stations.queueDelivery(ev.order) !== 'truck') app.ui?.toast(t(app.automation?.belt ? (app.stations.chuteAuto ? 'auto.toast.delivery' : 'panel.toast.delivery') : 'toast.delivery'), 'info'); app.audio?.play('bell'); app.events('deliveryReady', ev.order); }
  else if (ev.type === 'truckArrived') { for (const c of ev.contracts) app.cases.delivered(c.id ?? c); app.ui?.toast(t('toast.paid', { n: Math.round(ev.pay).toLocaleString(getLang() === 'de' ? 'de-DE' : 'en-US') }), 'money'); app.audio?.play('cash'); app.events('paid', ev); }
  else if (ev.type === 'truckBack') app.events('truckBack', ev);
  else if (ev.type === 'tripEvent') { if (ev.kind === 'robbery') for (const c of ev.contracts || []) app.cases.delivered(c.id ?? c); app.events('tripEvent', ev); }   // geraubte Kisten verschwinden vom Lkw
  else if (ev.type === 'levelUp') { app.ui?.toast(t('toast.level', { n: ev.level }), 'level'); app.audio?.play('level'); app.events('levelUp', ev); }
  else app.events(ev.type, ev);
}

// ---------- Start ----------
async function boot() {
  const bar = p => app.ui?.bootProgress?.(p);
  app.audio = new Audio(); app.ui = new UI(app); bar(.05);
  app.phys = new Physics(); await app.phys.init(); bar(.2);
  await A.loadAll(p => bar(.2 + p * .6));
  app.world = new World(renderer, scene, app.phys); app.world.build(); bar(.85);
  app.lightPool = new LightPool(app);   // feste Zahl Punktlichter je Bild (vor allen Modulen mit eigenen Lampen)
  app.items = new Items(scene, app.phys); app.cases = new Cases(app); app.stations = new Stations(app); app.fx = new FX(scene, app);
  app.phys.makePlayer(app.world.spawnPose().p);
  app.player = new Player(camera, app.phys, canvas); app.player.onStep = v => app.audio?.play('step', { vol: v });
  app.interact = new Interact(app);
  app.zones = app.use(new Zones()); app.vehicles = app.use(new Vehicles()); app.use(new Bulk()); app.automation = app.use(new Automation()); app.staff = app.use(new Staff()); app.tote = app.use(new Tote());
  app.icons = new Icons(app);   // Warenbilder (Etiketten, HUD, Laptop)
  app.light = app.use(new Light()); app.gi = app.use(new GI());   // vorberechnetes indirektes Licht (Lightmaps, nach light: liest dessen Tageszeit)
  app.life = app.use(new Life()); app.cine = app.use(new Cine());   // Licht/Atmosphäre, Lebendigkeit, Kamerafahrten
  app.weather = app.use(new Weather());   // Regen (gespeichert), nasse Flächen, kleine Effekte (Funken, Dampf, Atem)
  app.lab = app.use(new Lab()); app.shop = app.use(new Shop()); app.police = app.use(new Police());   // Drogenlabor, Hinterhofladen, Polizei (LABOR.md)
  app.hands = app.use(new Hands());   // eigene Hände in der Ich-Sicht, Ansehen-Modus (V)
  app.surface = app.use(new Surface());   // Abnutzung/Decals, Oberflächen-Korn, Bodenspiegelung (nach Halle 2/Labor/Laden: braucht deren Böden)
  app.outdoor = app.use(new Outdoor());   // Tauben im Hof, Straßenverkehr, Passanten, Wind
  app.coop = app.use(new Coop());   // Koop: Raum mit Code, Mitspieler-Figuren (Gast: Welt vom Host, speichert nie)
  app.secret = app.use(new Secret());   // versteckter Knopf hinter dem Büro-Schreibtisch (vor laptop3d: das setzt zuletzt die Kamera)
  app.batch = app.use(new Batch());   // ruhende Teile je Material/Zelle bündeln (weniger Zeichenaufrufe)
  app.laptop3d = app.use(new Laptop3D()); app.clipboard = app.use(new Clipboard());   // Laptop auf dem Büro-Bildschirm (zuletzt: setzt die Kamera), Auftrags-Klemmbrett
  app.eco = new Economy(); app.refresh();   // auch Module (Bauzäune, Anbauwand …) schon im Menü-Hintergrund
  const sp = app.world.spawnPose(); app.player.spawn(sp.p, sp.yaw);
  app.applySettings(); bar(1);
  // Waren-Darstellungen vorab bauen (erste Anzeige ohne Ruckler)
  app.ui.ready(); loop();
  setInterval(() => { if (!app.paused && app.eco) app.save('auto'); }, 30000);
  addEventListener('beforeunload', () => { if (app.eco && app.started) app.save('auto'); });
  document.addEventListener('visibilitychange', () => { if (document.hidden && app.started) app.save('auto'); });
}
let last = performance.now(), fpsAcc = 0, fpsN = 0;
function loop() {
  requestAnimationFrame(loop);
  const now = performance.now(), dt = Math.min(.05, (now - last) / 1000); last = now;
  fpsAcc += dt; fpsN++; if (fpsAcc > 1) { app.fps = fpsN / fpsAcc; fpsAcc = 0; fpsN = 0; }
  // app.timeScale (Tests/Zeitraffer): mehrere Spielschritte je Bild
  if (!app.paused) for (let k = 0, n = Math.max(1, app.timeScale | 0); k < n; k++) {
    app.time += dt;
    if (!app.coop?.guest) for (const ev of app.eco.update(dt)) onEco(ev);   // Koop-Gast: Wirtschaft läuft beim Host (Uhr/Geld kommen von dort)
    app.player.update(dt);
    app.phys.step(dt);
    app.awake = app.items.sync(); app.cases.update(dt); app.stations.update(dt);
    for (const m of app.modules) if (!app.coop?.skip(m.name)) safe(m.name, () => m.update?.(dt));
    safe('interact', () => app.interact.update(dt));
  }
  // Atmosphäre läuft auch im Menü/Pause weiter (Licht, Leben, Kamerafahrt im Titelmenü)
  for (const m of app.modules) if (m.frame) safe(m.name, () => m.frame(dt));
  safe('fx', () => app.fx.update(dt)); safe('ui', () => app.ui.update(dt));
  safe('post', () => app.post.render(dt));
}
// Ein Fehler in einem Modul/der Oberfläche darf das Bild nicht anhalten: melden (je Ort höchstens alle 5 s), weiterlaufen
const errAt = {};
function safe(name, f) {
  try { f(); } catch (e) { const t = performance.now(); if (!(t - (errAt[name] || -1e9) < 5000)) { errAt[name] = t; console.error(`[${name}]`, e); } }
}
boot().catch(e => { console.error(e); app.ui?.fatal?.(e); });
