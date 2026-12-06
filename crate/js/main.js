// Crate & Caliber – Start, Spielschleife, Ereignisse, Speichern/Laden.
// app (global als window.__cc für Tests) bündelt alles: renderer, scene, camera, phys, world, items, cases, stations, eco, player, interact, ui, audio, fx, t.
// Schnittstelle für ui.js: app.acceptOffer(id) · app.order(cart) · app.buyUpgrade(id) · app.dispatchTruck(i) · app.save(slot) · app.load(slot) · app.newGame()
//   app.pause(bool) · app.settings (sens, vol, quality, lang) · app.applySettings() · app.events(name, data) (Tutorial/Statistik hängen sich hier ein)
import * as THREE from 'three';
import './crisp.js';   // zuerst: Schrift-Texturen scharf (Shader-Baustein + Material-Haken, bevor ein Modul Materialien anlegt)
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
import { AudioDirector } from './audiodir.js';
import { SAVE_VERSION } from './data.js';
import { Zones } from './zones.js';
import { Vehicles } from './vehicles.js';
import { Automation } from './automation.js';
import { Staff } from './staff.js';
import { Tote } from './tote.js';
import { WoodCrate } from './woodcrate.js';   // Holzkisten für Waffen/Munition (Füllplatz, Stapler, Lager, Lkw)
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
import { Empire } from './empire.js';
import { Estate } from './estate.js';   // Grundstück Süd, Garage, Lounge, Wachhaus in 3D (estate.glb; Tor, Türen, Spielautomat, TV, Trophäen)
import { Outdoor } from './outdoor.js';
import { Laptop3D, Clipboard } from './laptop3d.js';
import { Hands } from './hands.js';
import { Weather } from './weather.js';
import { Surface } from './surface.js';
import { Custom } from './custom.js';
import { HDecor } from './hdecor.js';
import { Bulk } from './bulk.js';
import { Secret } from './secret.js';
import { Coop } from './coop.js';
import { Returns } from './returns.js';
import { HallDoor } from './halldoor.js';
import { Defense } from './defense.js';
import { EgoBody } from './egobody.js';   // eigener Körper beim Blick nach unten (Beine, Schuhe, Jacke)
import { AmmoBox } from './ammobox.js';   // offene Munitionsschachteln beim Magazinfüllen (Deckel, Patronen werden weniger)
import { Burglars } from './burglars.js';
import { Cars } from './cars.js';   // fahrbare Luxusautos aus der Garage (EMPIRE.md Phase 3)
import { Guards } from './guards.js';   // Wachleute als Figuren: Posten, Streife, Einsatz bei Einbruch (EMPIRE.md Phase 3)
import { Blood } from './blood.js';
import { Consume } from './consume.js';   // Konsumgüter, Pausenecke, Dart, Lieferdienst (consume.js)
import { Recycle } from './recycle.js';   // Recycling-Station (Schredder) für übrige Teile, Aufsätze, Munition
import { Rescue } from './rescue.js';   // Sicherheitsnetz: steckende/herausgefallene Ware an begehbare Stelle zurück
import { FirstTime } from './firsttime.js';
import { Vault } from './vault.js';   // geheimer Waffenraum hinter dem Büro (Bücherregal-Tür, Schränke, Geldlager)
import { RandomEvents } from './events.js';   // Zufallsereignisse: Planer + Laden & Unterwelt (EVENTS.md)
// Hallen-Ereignisse (Tauben, Katze, Strom, Dachleck, Lieferungen, Wetter, Personal, Prüfer, Radio, Erfolge): Ablauf-Schicht + Module (EVENTS-HALL.md)
import './sfx_events.js';
import { HallRunner } from './ev_runner.js';
import { Visitors } from './ev_visit.js';
import { EvHall } from './ev_hall.js';
import { EvTruck } from './ev_truck.js';
import { EvWeather } from './ev_weather.js';
import { EvStaff } from './ev_staff.js';
import { EvInspect } from './ev_inspect.js';
import { Radio } from './radio.js';
import { Achievements } from './achievements.js';
import { EvBoard } from './ev_board.js';
import { Logistics } from './logistics.js';
import { CoopMark } from './coopmark.js';
import { Pad } from './gamepad.js';   // Controller (Gamepad-API): Knöpfe → Tasten/Maus, Zeiger in Menü/Laptop, Symbole in Hinweisen

const app = window.__cc = { t, setLang, getLang, paused: true, time: 0, listeners: [], modules: [], hooks: [] };
// Erweiterungs-Module (zones, vehicles, automation, staff …): app.use(mod) mit optional
//   name · init(app) · refresh() (nach Kauf/Laden: aufstellen) · update(dt) · save() → JSON · load(d) · clear() (vor neuem Spiel/Laden)
// Interaktions-Haken: app.hooks.push({ primary(ia), secondary(ia), use(ia), key(code, ia), prompt(ia, P), block(ia) }) – Rückgabe true = erledigt
app.use = m => { app.modules.push(m); m.init?.(app); return m; };
app.refresh = () => { app.stations.refresh(); for (const m of app.modules) m.refresh?.(); app.warmShaders?.(); };
// alle Shader im Hintergrund vorübersetzen (nach Laden/Ausbau/Qualität; nachgeladene Modelle kommen etwas später → zweiter Durchgang)
app.warmShaders = () => { if (!app.lightPool) return; app.lightPool.warm(); clearTimeout(app._warmT); app._warmT = setTimeout(() => app.lightPool.warm(), 2500); };
app.settings = Object.assign({ sens: 1, vol: .8, music: .4, quality: 'high', fov: 72, padSens: 1, padInvert: false, padRumble: true }, SAVE.loadSettings());
// Grafik-Schalter (post, rays, life, intro, camBob, dayCycle): eigene Wahl, sonst Standard der Qualitätsstufe
app.gfx = k => app.settings[k] ?? GFX_DEF[app.settings.quality]?.[k] ?? true;

// ---------- Renderer ----------
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.setSize(innerWidth, innerHeight);
// Texturen (Schilder, Etiketten, Boden-Abnutzung) in der Ferne/schräg scharf: höchste anisotrope Filterung, die die Grafikkarte kann (Mac 16, vorher fest 4–8)
THREE.Texture.DEFAULT_ANISOTROPY = Math.max(1, Math.min(16, renderer.capabilities.getMaxAnisotropy()));
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = .92; renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(app.settings.fov, innerWidth / innerHeight, .1, 600);   // near 0,1 (vorher 0,03): 3,3× Tiefengenauigkeit gegen flackernde Wandschriften; nächstes Teil (MG in der Hand) 0,18 m
scene.add(camera);
Object.assign(app, { renderer, scene, camera });
app.post = new Post(app);
// Höchstes Pixelverhältnis (Retina: 2 = volle Schärfe, auf jeder Stufe)
// Leon 04.12.2026 „in der Tiefe alles unscharf, selbst Text an der Werkbank“: Hoch war auf 1,5 begrenzt und die Automatik ging bis 0,9 → Bild > 2× hochgezogen
// Leon 05.12.2026 „bei allen Grafikeinstellungen alles scharf, auch was weiter weg ist“: jede Stufe rendert in voller Bildschirmauflösung
// (Retina vorher: Niedrig 1 = halbe, Mittel 1,5 = ¾ Auflösung → hochgezogen, Schrift/Ferne weich). Die Stufen unterscheiden sich nur noch in Effekten.
const prMax = () => Math.min(devicePixelRatio, 2);
// Untergrenze der Automatik: nie unter 1 Bildpunkt je Punkt (darunter wird hochgezogen und alles matschig).
// Leon 04.12.2026 „alles unscharf“ (Full-HD-Bildschirm): vorher ohne Retina bis 0,75 → 1440×810 auf 1920×1080 gestreckt.
// Retina: höchstens auf 1,5 (vorher 1,2) – darunter wird die Ferne sichtbar weich.
const prMin = max => Math.min(max, Math.max(1, max * .75));
// Auflösung automatisch (Leon 03.12.2026: „auf hoher Grafik spielen, ohne dass das Spiel laggt“; Schalter app.gfx('autoRes'), alle Stufen an):
// fällt das Bild 2 s lang unter 48 fps, schaltet sie zuerst MSAA ab (Mittel/Hoch ohne Retina, nur bei voller Auflösung an), dann sinkt das Pixelverhältnis
// um 0,125 (bis prMin); hält es 4 s über 57 fps, geht es dieselbe Leiter wieder hinauf – aber 30 s lang nicht auf die Stufe,
// die zu langsam war (kein Hin und Her). Schnitt in TAA/AO: setSize.
let resSlow = 0, resFast = 0, resCap = Infinity, resCapT = 0;
const MSAA_LV = .0625;   // MSAA zählt auf der Leiter als halbe Stufe über voller Auflösung
function autoRes() {
  const P = app.post, max = prMax(), cur = renderer.getPixelRatio(), now = performance.now(), canMSAA = !!P.composer && P.msaaSamples > 0;
  if (!app.gfx('autoRes') || document.hidden || !app.fps) { resSlow = resFast = 0; if (cur > max + 1e-3) setPR(max); if (canMSAA && !P.msaaOn && cur >= max - 1e-3) P.setMSAA(true); return; }
  const min = prMin(max), step = .125, lv = cur + (P.msaaOn ? MSAA_LV : 0);
  if (now - resCapT > 30000) resCap = Infinity;
  if (app.fps < 48) {
    resFast = 0;
    if (++resSlow >= 2) {
      if (P.msaaOn) { resCap = lv; resCapT = now; P.setMSAA(false); resSlow = 0; }
      else if (cur > min + 1e-3) { resCap = lv; resCapT = now; setPR(Math.max(min, cur - step)); resSlow = 0; }
    }
  } else if (app.fps > 57) {
    resSlow = 0;
    if (++resFast >= 4) {
      const up = Math.min(max, cur + step);
      if (up > cur + 1e-3) { if (up < resCap - 1e-3) { setPR(up); resFast = 0; } }
      else if (canMSAA && !P.msaaOn && max + MSAA_LV < resCap - 1e-3) { P.setMSAA(true); resFast = 0; }
    }
  } else resSlow = resFast = 0;
}
function setPR(p) { renderer.setPixelRatio(p); app.post.setSize(innerWidth, innerHeight); app.resScale = p / prMax(); }
app.autoRes = autoRes;
app.applySettings = () => {
  camera.fov = app.settings.fov; camera.updateProjectionMatrix();
  if (app.player) app.player.sens = app.settings.sens;
  renderer.setPixelRatio(prMax()); resCap = Infinity; app.post.msaaOff = false;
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
app.gainXp = n => { if (app.coop?.guest || !app.eco) return; for (const ev of app.eco.gainXp(n)) onEco(ev); };   // Erfahrung für Fundsachen (vault.js, secret.js)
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
    else if (s.s === 'mount' || s.s === 'display' || s.s === 'bench') app.items.fixed(it, p, q, s.s, s.ref);   // bench: Tablett-Fach, Mod-Schale, Leergut (stations.rebind)
    else if (s.s === 'hand') { app.items.stash(it, 'hand'); handIds.push(it); }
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
  if (d.rackMig) app.zones?.relayRacks?.();   // alte Stände: Regale hatten 3 Fächer je Ebene → Ware in die 2 neuen Fächer einräumen
  if (d.trayMig) app.stations.packLooseParts();   // alte Stände: lose Einzelteile → Tabletts
  if (d.hallMig) hallMigrate();   // alte Stände (v < 5): Hallen-Umbau Vorschlag A → Ware/Kisten/Fahrzeuge von neu belegten Flächen holen
  if (d.player) app.player.spawn(new THREE.Vector3().fromArray(d.player.p), d.player.yaw);
  app.interact.loadHand(handIds); app.interact._view();   // eine Warenart; alte Stände mit zwei Händen: die zweite Art liegt vor dem Spieler
}
// Hallen-Umbau (Vorschlag A, Spielstand v5): lose Ware und Kisten, die jetzt in einer festen Hallen-Kollision (neue Gitter, Regalwände, Poller,
// Geheimraum-Wände …), im Geheimraum oder auf der entfernten Galerie liegen, wandern auf die Abladefläche; Fahrzeuge dort zurück auf ihren Parkplatz.
function hallMigrate() {
  const W = app.world, boxes = [];
  for (const n of ['hall', 'hall2']) {
    const r = A.tpl(n); if (!r) continue; r.updateMatrixWorld(true);
    for (const b of A.colBoxes(r, r, p => p.userData?.part === 'annex_wall' || /^door_/.test(p.userData?.part || ''))) {
      const m = new THREE.Matrix4().compose(new THREE.Vector3().fromArray(b.c), new THREE.Quaternion().fromArray(b.q), new THREE.Vector3(1, 1, 1)).premultiply(r.matrixWorld);
      boxes.push({ inv: m.clone().invert(), h: b.h });
    }
  }
  const room = (() => { try { const v = W.spots.spot_vault?.ud?.room; return typeof v === 'string' ? JSON.parse(v) : v; } catch (e) { return null; } })();
  const _l = new THREE.Vector3();
  const blocked = p => {
    if (room && p.x > room[0] - .3 && p.x < room[1] && -p.z > room[2] && -p.z < room[3] + .3) return true;          // Geheimraum (Blender-Achsen)
    if (p.y > 2.6 && p.x < -16.4) return true;                                                                       // ehemalige Galerie in Halle 2
    for (const B of boxes) { _l.copy(p).applyMatrix4(B.inv); if (Math.abs(_l.x) < B.h[0] + .03 && Math.abs(_l.y) < B.h[1] + .03 && Math.abs(_l.z) < B.h[2] + .03) return true; }
    return false;
  };
  const pad = (W.spots.spot_pad?.p || new THREE.Vector3(-12.3, 0, -2.6)).clone(); let k = 0;
  const nextPlace = () => { for (;;) { const i = k++, p = pad.clone().add(new THREE.Vector3((i % 5 - 2) * .55, .25 + Math.floor(i / 25) * .3, (Math.floor(i / 5) % 5 - 2) * .55)); if (!blocked(p) || k > 200) return p; } };
  let n = 0;
  for (const it of [...app.items.map.values()]) if (it.state === 'free' && blocked(it.pose.p)) { app.items.free(it, nextPlace(), it.pose.q.clone(), { sleep: false }); n++; }
  for (const C of app.cases.all()) if (!C.carried && C.obj?.parent === app.scene && blocked(C.obj.position.clone().setY(C.obj.position.y + .2))) { C.obj.position.copy(nextPlace()).setY(.3); app.cases._rebody?.(C); n++; }
  n += app.vehicles?.relocate?.(blocked) || 0;
  if (n) console.info('[save] Hallen-Umbau: ' + n + ' Teile/Fahrzeuge umgesetzt');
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
  else if (ev.type === 'buyerPaid') { app.ui?.toast(t('toast.buyerPaid', { n: Math.round(ev.pay).toLocaleString(getLang() === 'de' ? 'de-DE' : 'en-US') }), 'money'); app.audio?.play('cash'); app.events('buyerPaid', ev); }   // Großabnehmer (Holzkisten, woodcrate.js)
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
  app.use(new HallDoor());   // Personentür zum Lkw-Hof (halldoor.js, automatisch; vor staff: Laufwege sehen die Tür nicht als Wand)
  app.use(new Returns());   // Leergut-Rückgabe neben dem Schaltpult (returns.js, setzt app.returns; vor staff: Laufwege sehen die Box)
  app.use(new Recycle());   // Recycling-Station nahe der Werkstatt (recycle.js, setzt app.recycle; vor staff wie die Leergut-Box)
  app.use(new Consume());   // Konsumgüter & Pausenecke (consume.js, setzt app.consume; vor staff: Laufwege sehen die Automaten)
  app.zones = app.use(new Zones()); app.vehicles = app.use(new Vehicles()); app.use(new Bulk()); app.automation = app.use(new Automation()); app.staff = app.use(new Staff()); app.tote = app.use(new Tote());
  app.rescue = app.use(new Rescue());   // lose Ware in Wänden/unter dem Boden → nächste begehbare Stelle (rescue.js, nach staff: nutzt dessen Laufgitter)
  app.woodcrate = app.use(new WoodCrate());   // Holzkisten (nach tote: eigener Haken davor; nach vehicles: Gabeln kennen die Kisten)
  app.icons = new Icons(app);   // Warenbilder (Etiketten, HUD, Laptop)
  app.light = app.use(new Light()); app.gi = app.use(new GI());   // vorberechnetes indirektes Licht (Lightmaps, nach light: liest dessen Tageszeit)
  app.life = app.use(new Life()); app.cine = app.use(new Cine());   // Licht/Atmosphäre, Lebendigkeit, Kamerafahrten
  app.weather = app.use(new Weather());   // Regen (gespeichert), nasse Flächen, kleine Effekte (Funken, Dampf, Atem)
  app.lab = app.use(new Lab()); app.shop = app.use(new Shop()); app.police = app.use(new Police());   // Drogenlabor, Hinterhofladen, Polizei (LABOR.md)
  app.use(new Empire());   // Imperium, Macht & Schutz, Luxus (empire.js, EMPIRE.md; setzt app.empire, eco.perk)
  app.randomEvents = app.use(new RandomEvents());   // Zufallsereignisse (events.js, EVENTS.md): nach Laden/Polizei, Haken vor dem Laden
  app.hands = app.use(new Hands());   // eigene Hände in der Ich-Sicht, Ansehen-Modus (V)
  app.custom = app.use(new Custom()); app.use(new HDecor());   // Gestaltung: Farben/Licht je Bereich, Laptop-Reiter „Gestalten“ (custom.js; nach Licht/Labor/Zonen: tönt deren Lampen)
  app.surface = app.use(new Surface());   // Abnutzung/Decals, Oberflächen-Korn, Bodenspiegelung (nach Halle 2/Labor/Laden: braucht deren Böden)
  app.outdoor = app.use(new Outdoor());   // Tauben im Hof, Straßenverkehr, Passanten, Wind
  app.coop = app.use(new Coop());   // Koop: Raum mit Code, Mitspieler-Figuren (Gast: Welt vom Host, speichert nie)
  app.use(new Estate());   // Grundstück Süd & Luxus in 3D (estate.js; nach coop: eigener Haken vor dem Koop-Haken, damit Automat/TV beim Gast lokal laufen)
  app.blood = app.use(new Blood()); app.burglars = app.use(new Burglars());   // Blut/Putzen, Einbrecher + Container (nach coop: Koop-Spiegel)
  app.defense = app.use(new Defense());   // Waffen ziehen/schießen, Magazine, Gürtel, Weste, Lebenspunkte (Haken direkt nach coop)
  app.egoBody = app.use(new EgoBody());   // nach defense: übernimmt dessen Gürtel/Weste-Lage
  app.use(new Guards());   // Wachleute (guards.js, setzt app.guards; nach estate/burglars/defense: Posten, Tor-Öffner, Ziele, Schuss-FX)
  app.use(new Cars());   // Luxusautos (cars.js, setzt app.cars; nach Guards eingehängt → sein Haken kommt zuerst: am Steuer gehören die Tasten dem Auto)
  app.ammobox = app.use(new AmmoBox());   // angebrochene/gerade gefüllte Munitionsschachteln offen mit sichtbaren Patronen (ammobox.js)
  app.use(new FirstTime());   // Erstmals-Hinweise: app.firstTime(id) (firsttime.js, crate/TUTORIAL.md)
  app.vault = app.use(new Vault());   // geheimer Waffenraum (nach police/coop: hängt sich in Razzia und Bestand ein)
  app.secret = app.use(new Secret());   // versteckter Knopf hinter dem Büro-Schreibtisch (vor laptop3d: das setzt zuletzt die Kamera)
  app.batch = app.use(new Batch());   // ruhende Teile je Material/Zelle bündeln (weniger Zeichenaufrufe)
  app.laptop3d = app.use(new Laptop3D()); app.clipboard = app.use(new Clipboard());   // Laptop auf dem Büro-Bildschirm (zuletzt: setzt die Kamera), Auftrags-Klemmbrett
  // Hallen-Ereignisse: Ablauf-Schicht zuerst (meldet sie beim Planer events.js an, ev_runner.js), dann die Ereignisse
  app.use(new HallRunner()); app.use(new Visitors()); app.use(new EvHall()); app.evTruck = app.use(new EvTruck()); app.use(new EvWeather()); app.use(new EvStaff());
  app.use(new EvInspect()); app.radio = app.use(new Radio()); app.use(new Achievements()); app.use(new EvBoard());
  app.use(new Pad());   // Controller (gamepad.js, setzt app.pad)
  app.use(new Logistics());
  app.use(new AudioDirector());   // Klang-Regie: Musik-Stimmung, Raum (Halle/Hof), Hörer, Radio (audiodir.js)
  app.use(new CoopMark());   // Koop: Stelle markieren (X / LB + ↓), coopmark.js   // Lager-Reiter, Fachleuchten, Bau-Tafel, Lieferschein, Lkw-Ladeplan, Wegweiser (logistics.js, setzt app.logi)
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
  fpsAcc += dt; fpsN++; if (fpsAcc > 1) { app.fps = fpsN / fpsAcc; fpsAcc = 0; fpsN = 0; safe('autoRes', () => app.autoRes()); }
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
