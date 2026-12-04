// Regeln der Spiellogik ohne Browser: node crate/tools/rules.mjs → endet mit RULES OK (sonst Exit-Code 1)
import { Economy, linesFit, kitCost, fitsCrateOne } from '../js/economy.js';
import {
  WEAPONS, MODS, AMMO, CLIENTS, REGIONS, LEVELS, UPGRADES, UPGRADE_IDS, UPGRADE_CATS, ZONES, STAFF, STAFF_IDS, needsOf, ALL_KEYS, kindOf, fitsMod, valueOf,
  TRUCK_EVENTS, TURBO_FACTOR, FAIL_XP, START_MONEY, OFFER_COUNT, OFFER_REFRESH, OFFER_LIFE, DELIVERY_DELAY, TRUCK_FUEL, SAVE_VERSION, HAND_CAP,
  INGREDIENTS, INGREDIENT_IDS, BATCHES, BATCH_IDS, WARES, WARE_IDS, LAB_RECIPES, LAB_STATIONS, LAB_YIELD, PRIME_Q, SHOP, HEAT, RENT, POWER, COST_EVERY,
  footprint, todAt, hourAt, dayAt, dayStartAt, DAY, CRATE_IN, BUYER,
} from '../js/data.js';

let fail = 0;
const ok = (c, m) => { if (!c) { console.log('✗ ' + m); fail++; } else if (!QUIET) console.log('✓ ' + m); };
let QUIET = false;
const near = (a, b, e = 1e-6) => Math.abs(a - b) <= e;
const clone = x => JSON.parse(JSON.stringify(x));
const xpFor = lvl => LEVELS[lvl - 1];

// ---------- Startzustand ----------
{
  const e = new Economy(Economy.fresh(7));
  const S = e.S;
  ok(S.v === SAVE_VERSION && S.money === START_MONEY && S.xp === 0 && S.time === 0, 'Start: Version, Geld, xp, Zeit');
  ok(e.level() === 1 && e.levelInfo().need === LEVELS[1] && e.levelInfo().frac === 0, 'Start: Stufe 1, levelInfo');
  ok(S.offers.length === OFFER_COUNT, 'Start: OFFER_COUNT Angebote');
  ok(S.trucks.length === 1 && S.trucks[0].status === 'dock' && e.truckPhase(S.trucks[0]).phase === 'dock', 'Start: ein Lkw am Tor');
  ok(e.handCap() === HAND_CAP[0] && e.deliveryDelay() === DELIVERY_DELAY[0] && e.truckCap() === 2 && e.rackCount() === 2 && e.benchCount() === 1 && e.packCount() === 1 && e.truckCount() === 1 && e.wallCount() === 1, 'Start: Ausbau-Werte');
  const t = S.offers[0];
  ok(t.client === 'blackridge' && t.region === 'ironhall' && t.tutorial, 'Tutorial: Kunde/Region');
  ok(JSON.stringify(t.lines) === JSON.stringify([{ key: 'w:kestrel', mods: ['reddot'], qty: 2 }, { key: 'w:vexp9', mods: [], qty: 2 }, { key: 'a:a9', mods: [], qty: 3 }, { key: 'a:a762', mods: [], qty: 2 }]), 'Tutorial: Zeilen fest');
  ok(t.pay % 10 === 0 && t.pay > 0 && t.xp === Math.round(t.pay / 40), 'Tutorial: pay/xp');
  ok(linesFit(t.lines), 'Tutorial passt in die Kiste');
  ok(JSON.stringify(Economy.fresh(1).offers[0].lines) === JSON.stringify(Economy.fresh(999).offers[0].lines), 'Tutorial unabhängig vom Seed');
  const sl = e.shopList();
  ok(sl.length === ALL_KEYS.filter(k => kindOf(k).buyable).length && sl.every(x => x.cat === x.key[0]) && !sl.some(x => /^[bd]:/.test(x.key)) && sl.find(x => x.key === 'i:seeds').locked && sl.find(x => x.key === 'w:falcon').locked && !sl.find(x => x.key === 'k:kestrel').locked && sl.find(x => x.key === 'k:kestrel').price === WEAPONS.kestrel.kit, 'shopList: Preise, gesperrt nach Stufe');
  ok(e.unlocked('k:kestrel') && !e.unlocked('k:falcon') && !e.unlocked('m:holo') && e.unlocked('a:a9') && !e.unlocked('a:a50') && !e.unlocked('x:nix'), 'unlocked nach Stufe (Bausatz = Stufe der Waffe)');
}

// ---------- Kaufen / Liefern ----------
{
  const e = new Economy(Economy.fresh(3));
  const r = e.order({ 'k:kestrel': 2, 'm:reddot': 1, 'a:a9': 0 });
  ok(r.ok && r.order.total === 2 * WEAPONS.kestrel.kit + MODS.reddot.buy && e.S.money === START_MONEY - r.order.total, 'Bestellung zieht Geld ab');
  ok(r.order.lines.length === 2 && r.order.at === DELIVERY_DELAY[0], 'Bestellung: Zeilen ohne Menge 0, Ankunft nach deliveryDelay');
  ok(e.S.log.at(-1).n === -r.order.total && e.S.stats.spent === r.order.total && e.S.stats.ordered === 3, 'Buchung + Statistik');
  ok(e.order({ 'k:falcon': 1 }).err === 'locked', 'Gesperrte Ware nicht bestellbar');
  ok(e.order({}).err === 'empty' && e.order({ 'w:nix': 1 }).err === 'unknown', 'Leere/unbekannte Bestellung');
  const m0 = e.S.money;
  ok(e.order({ 'w:kestrel': 100 }).err === 'money' && e.S.money === m0, 'Zu wenig Geld → Fehler, nichts abgezogen');
  ok(!e.spend(1e9, 'x') && e.canAfford(m0) && !e.canAfford(m0 + 1), 'spend/canAfford');
  let ev = e.update(DELIVERY_DELAY[0] - .1);
  ok(!ev.some(x => x.type === 'delivery'), 'Vor Ablauf keine Lieferung');
  ev = e.update(.2);
  ok(ev.filter(x => x.type === 'delivery').length === 1 && ev[0].order.id === r.order.id && e.S.orders.length === 0, 'Lieferung nach Zeit');
  for (let i = 0; i < 60; i++) { e.earn(1, 'x'); }
  ok(e.S.log.length === 50, 'Log hält 50 Buchungen');
}

// ---------- Annehmen / Packen ----------
{
  const e = new Economy(Economy.fresh(11));
  const t = e.offers()[0];
  ok(e.accept(t.id, 1).err === 'station', 'Packplatz außerhalb → Fehler');
  const a = e.accept(t.id, 0);
  ok(a.ok && a.contract.status === 'open' && a.contract.station === 0 && e.contracts().length === 1 && e.offers().length === OFFER_COUNT - 1, 'accept: Auftrag aktiv, Angebot weg');
  ok(e.accept(e.offers()[0].id, 0).err === 'busy', 'Packplatz belegt');
  let ev = e.update(OFFER_REFRESH - .5);
  ok(!ev.some(x => x.type === 'offerNew'), 'Ersatz noch nicht da');
  ev = e.update(1);
  ok(ev.some(x => x.type === 'offerNew') && e.offers().length === OFFER_COUNT, 'Ersatzangebot nach OFFER_REFRESH');
  const id = t.id;
  ok(e.matches({ key: 'w:kestrel', mods: ['reddot', 'light'] }, { key: 'w:kestrel', mods: ['light', 'reddot'] }), 'matches: Mod-Reihenfolge egal');
  ok(!e.matches({ key: 'w:kestrel', mods: ['reddot'] }, { key: 'w:kestrel', mods: [] }) && !e.matches({ key: 'w:kestrel', mods: [] }, { key: 'k:kestrel', mods: [] }), 'matches: Mods/Bausatz zählen');
  ok(!e.matches({ key: 'w:kestrel', mods: ['reddot'] }, { key: 'w:kestrel', mods: ['reddot', 'reddot'] }), 'matches: gleiche Menge');
  let items = [{ key: 'w:kestrel', mods: ['reddot'] }, { key: 'a:a9', mods: [] }, { key: 'w:vexp9' }];
  let rem = e.remaining(id, items);
  const q = k => (rem.find(x => x.key === k) || { qty: 0 }).qty;
  ok(q('w:kestrel') === 1 && q('w:vexp9') === 1 && q('a:a9') === 2 && q('a:a762') === 2 && rem.extra.length === 0, 'remaining: Restmengen');
  ok(!e.complete(id, items), 'complete: unvollständig');
  items = [
    { key: 'a:a762', mods: [] }, { key: 'w:kestrel', mods: ['reddot'] }, { key: 'a:a9', mods: [] }, { key: 'w:vexp9', mods: [] },
    { key: 'a:a9', mods: [] }, { key: 'w:kestrel', mods: ['reddot'] }, { key: 'a:a762', mods: [] }, { key: 'w:vexp9', mods: [] }, { key: 'a:a9', mods: [] },
  ];
  ok(e.complete(id, items) && e.remaining(id, items).length === 0, 'complete: exakt erfüllt');
  rem = e.remaining(id, [...items, { key: 'w:kestrel', mods: [] }]);
  ok(rem.length === 0 && rem.extra.length === 1 && rem.extra[0].key === 'w:kestrel' && !e.complete(id, [...items, { key: 'w:kestrel', mods: [] }]), 'Überzähliges → extra, nicht complete');
  ok(!e.complete(id, items.map(x => x.key === 'w:kestrel' ? { key: 'w:kestrel', mods: [] } : x)), 'Falsche Mods → nicht complete');
  ok(e.setStatus(id, 'sealed').ok && e.contract(id).status === 'sealed' && e.setStatus(id, 'bogus').err === 'status' && e.setStatus(id, 'shipped').err === 'status', 'setStatus');
}

// ---------- Lkw ----------
{
  const e = new Economy(Economy.fresh(5));
  const t = e.offers()[0];
  e.accept(t.id, 0);
  const tr = e.S.trucks[0];
  ok(e.dispatch(0, [t.id]).err === 'notloaded', 'dispatch: nur verladene Aufträge');
  e.setStatus(t.id, 'loaded');
  ok(e.dispatch(0, []).err === 'empty' && e.dispatch(9, [t.id]).err === 'unknown', 'dispatch: Fehlerfälle');
  const m0 = e.S.money, xp0 = e.S.xp;
  const d = e.dispatch(0, [t.id]);
  const dur = REGIONS.ironhall.dist;
  ok(d.ok && tr.status === 'out' && tr.dur === dur && d.fuel === Math.round(TRUCK_FUEL * dur * 2) && e.S.money === m0 - d.fuel, 'dispatch: Fahrzeit = Entfernung, Sprit abgezogen');
  ok(e.setStatus(t.id, 'open').err === 'onroad' && e.cancel(t.id).err === 'onroad' && e.dispatch(0, [t.id]).err === 'away', 'Unterwegs: keine Änderung');
  const phases = [];
  const seen = new Set();
  let arrived = null, back = null;
  QUIET = true;
  for (let s = 0; s < 2 * dur + 5; s += .5) {
    const ph = e.truckPhase(tr);
    if (!seen.has(ph.phase)) { seen.add(ph.phase); phases.push(ph.phase); }
    ok(ph.p >= 0 && ph.p <= 1, 'truckPhase p in 0..1');
    const ev = e.update(.5);
    for (const x of ev) { if (x.type === 'truckArrived') arrived = { x, at: e.S.time }; if (x.type === 'truckBack') back = { x, at: e.S.time }; }
  }
  QUIET = false;
  ok(phases.join(',') === 'leaving,away,arriving,dock', 'truckPhase-Verlauf leaving → away → arriving → dock (' + phases.join(',') + ')');
  ok(arrived && near(arrived.at, dur) && arrived.x.pay === t.pay && arrived.x.contracts[0].status === 'shipped', 'Ankunft nach Fahrzeit, bezahlt');
  ok(e.S.money === m0 - d.fuel + t.pay && e.S.xp === xp0 + t.xp && e.S.stats.delivered === 1 && !e.contract(t.id), 'Geld/xp/Statistik, Auftrag entfernt');
  ok(back && near(back.at, 2 * dur) && tr.status === 'dock' && tr.load.length === 0, 'Rückkehr nach gleicher Fahrzeit');
  // Mehrere Ziele
  const e2 = new Economy(Economy.fresh(5));
  e2.S.upgrades.pack2 = true;
  const fake = (id, region, station) => { e2.S.active.push({ id, client: 'blackridge', region, lines: [{ key: 'a:a9', mods: [], qty: 1 }], pay: 100, xp: 3, exp: 0, station, status: 'loaded' }); };
  fake(901, 'ironhall', 0); fake(902, 'islands', 1); fake(903, 'portesk', 0);
  ok(e2.dispatch(0, [901, 902, 903]).err === 'cap', 'truckCap 2');
  const d2 = e2.dispatch(0, [901, 902]);
  ok(d2.ok && d2.dur === REGIONS.islands.dist + 10 && e2.S.trucks[0].dest === 'islands', 'Fahrzeit: größte Entfernung + 10 s je weiterem Ziel');
  // Kein Geld → Sprit bei Ankunft
  const e3 = new Economy(Economy.fresh(5));
  e3.S.active.push({ id: 950, client: 'blackridge', region: 'ironhall', lines: [], pay: 500, xp: 1, exp: 0, station: 0, status: 'loaded' });
  e3.S.money = 0;
  const d3 = e3.dispatch(0, [950]);
  Object.assign(e3.S.trucks[0], { ev: null, delay: 0 });          // Testeingriff: ruhige Fahrt
  e3.update(REGIONS.ironhall.dist + 1);
  ok(d3.ok && e3.S.money === 500 - d3.fuel, 'Ohne Geld: Sprit wird vom Erlös abgezogen');
}

// ---------- Stufen / Freischaltung ----------
{
  const e = new Economy(Economy.fresh(8));
  const t = e.offers()[0];
  e.accept(t.id, 0); e.setStatus(t.id, 'loaded');
  e.S.xp = LEVELS[1] - 1;
  ok(!e.unlocked('w:falcon') && e.upgradeList().find(u => u.id === 'express').locked, 'Vor Aufstieg gesperrt');
  e.dispatch(0, [t.id]);
  const ev = e.update(200);
  const lu = ev.filter(x => x.type === 'levelUp').map(x => x.level);
  ok(lu.length === 1 && lu[0] === 2 && e.level() === 2, 'levelUp-Ereignis');
  ok(e.unlocked('w:falcon') && e.unlocked('k:falcon') && e.unlocked('m:holo') && !e.unlocked('w:viper'), 'Freischaltung Stufe 2');
  e.S.xp = LEVELS[1] + 2 * 60;
  const li = e.levelInfo();
  ok(li.lvl === 2 && li.cur === 120 && li.need === LEVELS[2] - LEVELS[1] && near(li.frac, 120 / li.need), 'levelInfo');
  e.S.xp = 1e6;
  ok(e.level() === LEVELS.length && e.levelInfo().frac === 1, 'Höchststufe');
  const e2 = new Economy(Economy.fresh(8));
  e2.S.xp = 400;
  const ev2 = e2.update(0);
  ok(ev2.length === 0, 'update(0) ohne Ereignisse');
}

// ---------- Abbrechen ----------
{
  const e = new Economy(Economy.fresh(12));
  const t = e.offers()[0];
  e.accept(t.id, 0);
  e.S.xp = 500;
  const m0 = e.S.money;
  ok(e.cancel(t.id).ok && e.S.xp === 500 - Math.round(t.xp * .1) && e.S.money === m0 && !e.contract(t.id), 'cancel: xp −10 %, kein Geld');
  const t2 = e.offers()[0]; e.accept(t2.id, 0);
  e.S.xp = LEVELS[2] + 1;
  e.cancel(t2.id);
  ok(e.S.xp === LEVELS[2] && e.level() === 3, 'cancel: nie unter Stufengrenze');
  const e2 = new Economy(Economy.fresh(12)); const t3 = e2.offers()[0]; e2.accept(t3.id, 0);
  e2.cancel(t3.id);
  ok(e2.S.xp === 0, 'cancel: nie unter 0');
  ok(e.cancel(12345).err === 'unknown', 'cancel: unbekannt');
}

// ---------- Ausbauten ----------
{
  const SPEC = ['z_racks', 'rack3', 'rack4', 'rack5', 'rack6', 'z_workshop', 'bench2', 'z_dock2', 'pack2', 'truck2', 'z_dock3', 'pack3', 'truck3', 'z_showroom', 'wall2', 'neon',
    'z_range', 'range', 'hall2', ...[1, 2, 3, 4, 5, 6, 7, 8].map(i => 'hrack' + i), 'cratestore', 'carry1', 'carry2', 'carry3', 'cart', 'jack', 'forklift', 'express', 'driver', 'air', 'modjig', 'directpack',
    'belt', 'sorter', 'assembler', 'modbot', 'packbot', 'loader', 'sw_dispatch', 'sw_reorder', 'sw_accept', 'bigtruck', 'heavytruck', 'turbo', 'armor', 'insurance',
    'z_lab', 'growbox1', 'growbox2', 'dryrack', 'packtable', 'stash', 'reactor', 'press', 'z_lab2', 'extractor', 'shroom', 'mixer', 'sprinkler', 'vacuum', 'analyzer', 'climate',
    'lawyer', 'shop', 'shop_neon', 'shop_case', 'shop_cam', 'shop_uv', 'pnet', 'breakroom', 'humidor',   // shop_uv: Geldprüfgerät (EVENTS.md) · pnet: Taubenschutz-Netz (EVENTS-HALL.md) · breakroom/humidor: Pausenecke, Zigarren (CONSUME.md)
    'alarm', 'cams', 'gates', 'burg_ins',   // Sicherheit gegen Einbrecher (defense.js/burglars.js)
    'guardhouse', 'lot_south', 'garage3', 'lounge'];   // Wachhaus, Luxus (EMPIRE.md)
  ok(SPEC.every(id => UPGRADES[id]) && UPGRADE_IDS.length === SPEC.length, 'Alle Ausbauten aus AUSBAU.md + LABOR.md vorhanden (' + UPGRADE_IDS.length + ')');
  const LAB_SPEC = { z_lab: [20000, 5], growbox1: [3000, 5], growbox2: [3000, 5], dryrack: [1500, 5], reactor: [12000, 5], press: [8000, 5], packtable: [2000, 5], stash: [6000, 5], lawyer: [8000, 5],
    shop: [15000, 3], shop_neon: [1200, 3], shop_case: [3500, 4], shop_cam: [2500, 4] };
  ok(Object.entries(LAB_SPEC).every(([id, [c, l]]) => UPGRADES[id].cost === c && UPGRADES[id].lvl === l), 'Labor/Laden: Kosten + Stufen wie LABOR.md');
  ok(['growbox1', 'dryrack', 'reactor', 'press', 'packtable', 'stash'].every(id => UPGRADES[id].cat === 'lab' && needsOf(id).includes('z_lab')) && ['shop_neon', 'shop_case', 'shop_cam'].every(id => UPGRADES[id].cat === 'shop' && needsOf(id).includes('shop')), 'Labor braucht z_lab, Laden-Teile brauchen shop');
  ok(UPGRADE_IDS.every(id => UPGRADE_CATS.includes(UPGRADES[id].cat) && UPGRADES[id].cost > 0 && UPGRADES[id].lvl >= 1), 'Ausbauten: cat/cost/lvl gültig');
  ok(UPGRADE_IDS.every(id => needsOf(id).every(n => UPGRADES[n] && UPGRADES[n].lvl <= UPGRADES[id].lvl)), 'Voraussetzungen existieren, nie höhere Stufe');
  const depth = (id, seen = new Set()) => { if (seen.has(id)) return Infinity; seen.add(id); return 1 + Math.max(0, ...needsOf(id).map(n => depth(n, new Set(seen)))); };
  ok(UPGRADE_IDS.every(id => Number.isFinite(depth(id))), 'Voraussetzungen ohne Kreis');
  ok(ZONES.every(z => UPGRADES[z]?.cat === 'hall') && STAFF_IDS.join() === 'stocker,fitter,packer,trucker,clerk,chemist' && STAFF.clerk.hire === 3500 && STAFF.clerk.wage === 40 && STAFF.clerk.need === 'shop', 'Zonen + Personal-ids (clerk braucht shop)');
  const e = new Economy(Economy.fresh(9));
  ok(e.buyUpgrade('rack4').err === 'level' && e.buyUpgrade('nope').err === 'unknown', 'Upgrade: Stufe/unbekannt');
  ok(e.buyUpgrade('rack3').err === 'need' && !e.zone('racks'), 'rack3 braucht z_racks');
  const m0 = e.S.money;
  ok(e.buyUpgrade('z_racks').ok && e.buyUpgrade('rack3').ok && e.S.money === m0 - UPGRADES.z_racks.cost - UPGRADES.rack3.cost && e.rackCount() === 3, 'z_racks + rack3 gekauft, Kosten');
  ok(e.zone('racks') && e.zone('z_racks') && !e.zone('workshop') && !e.zone('hall2'), 'zone(id)');
  ok(e.buyUpgrade('rack3').err === 'owned', 'Doppelkauf');
  e.S.xp = xpFor(3);
  const u3 = e.upgradeList().find(x => x.id === 'truck3');
  ok(u3.cat === 'fleet' && u3.need.join() === 'z_dock3,truck2' && u3.missing.length === 2 && !u3.needOk, 'upgradeList: need als Liste + missing');
  ok(e.upgradeList('carry').every(u => u.cat === 'carry') && e.upgradeList('carry').length === 6, 'upgradeList(cat)');
  e.S.money = 1e6; e.S.xp = xpFor(5);
  ok(e.buyUpgrade('pack3').err === 'need' && e.buyUpgrade('hrack1').err === 'need', 'pack3/hrack1: Voraussetzung');
  for (const id of ['rack4', 'rack5', 'rack6', 'carry1', 'carry2', 'express', 'z_workshop', 'bench2', 'z_dock2', 'pack2', 'z_dock3', 'pack3', 'z_showroom', 'wall2', 'bigtruck', 'truck2']) ok(e.buyUpgrade(id).ok, 'Upgrade ' + id);
  ok(e.rackCount() === 6 && e.handCap() === HAND_CAP[2] && e.deliveryDelay() === DELIVERY_DELAY[1] && e.benchCount() === 2 && e.packCount() === 3 && e.wallCount() === 2 && e.truckCap() === 4, 'Ausbau-Werte');
  ok(e.S.trucks.length === 2 && e.S.trucks[1].id === 1 && e.S.trucks[1].bay === 1 && e.S.trucks[1].status === 'dock', 'truck2 legt Lkw an');
  ok(e.buyUpgrade('truck3').ok && e.S.trucks.length === 3 && e.truckCount() === 3, 'truck3 → 3 Lkw');
  ok(e.buyUpgrade('carry3').ok && e.handCap() === 16 && HAND_CAP.join() === '6,8,12,16', 'carry1..3 → 8/12/16');
  ok(e.hrackCount() === 0 && e.buyUpgrade('hall2').ok && e.zone('hall2') && e.buyUpgrade('hrack2').err === 'need', 'hall2, hrack der Reihe nach');
  for (let i = 1; i <= 8; i++) e.buyUpgrade('hrack' + i);
  ok(e.hrackCount() === 8, 'hrackCount 8');
  ok(e.truckKind() === 'std' && e.tripFactor() === 1 && !e.armored(), 'Lkw-Art std');
  e.buyUpgrade('armor'); e.buyUpgrade('turbo');
  ok(e.truckKind() === 'armor' && e.armored() && e.tripFactor() === TURBO_FACTOR && e.truckCap() === 4, 'armor/turbo');
  e.S.xp = xpFor(6);
  ok(e.buyUpgrade('heavytruck').ok && e.truckCap() === 6 && e.truckKind() === 'heavy' && e.armored(), 'heavytruck: 6 Kisten (Panzerung bleibt)');
  e.S.money = 10;
  const u = e.upgradeList().find(x => x.id === 'neon');
  ok(u && !u.owned && !u.locked && u.needOk && e.buyUpgrade('neon').err === 'money', 'Upgrade: zu wenig Geld');
  ok(e.upgradeList().find(x => x.id === 'rack6').owned, 'upgradeList owned');
  // turbo: Fahrzeit −25 %, Sprit nach Strecke
  const f = new Economy(Economy.fresh(3));
  f.S.active.push({ id: 700, client: 'blackridge', region: 'islands', lines: [], pay: 100, xp: 1, exp: 0, station: 0, status: 'loaded' });
  const t0 = f.tripTime([700]), f0 = f.fuelCost([700]);
  f.S.upgrades.turbo = true;
  ok(near(f.tripTime([700]), t0 * .75) && f.fuelCost([700]) === f0 && f.tripTime([700], true) === t0, 'turbo: Fahrzeit × 0,75, Sprit gleich');
}

// ---------- Personal + Lohn + Streik ----------
{
  const e = new Economy(Economy.fresh(21));
  ok(e.hire('stocker').err === 'level' && e.hire('boss').err === 'unknown', 'hire: Stufe/unbekannt');
  e.S.xp = xpFor(3);
  const m0 = e.S.money;
  ok(e.hire('stocker').ok && e.S.money === m0 - STAFF.stocker.hire && e.staffCount('stocker') === 1 && e.hire('stocker').err === 'owned', 'Lagerist eingestellt, nur einer');
  ok(e.hire('fitter').err === 'level', 'Monteur ab Stufe 4');
  const st = e.staff().find(x => x.role === 'stocker');
  ok(e.staff().length === STAFF_IDS.length && st.n === 1 && st.wage === STAFF.stocker.wage && st.active && e.wagePerMin() === 30 && e.staffActive() && e.staffActive('stocker') && !e.staffActive('packer'), 'staff(): Liste mit Lohn');
  let ev = e.update(59.5);
  ok(!ev.some(x => x.type === 'wage'), 'Kein Lohn vor voller Minute');
  ev = e.update(.5);
  const w = ev.filter(x => x.type === 'wage');
  ok(w.length === 1 && w[0].n === 30 && e.S.money === m0 - STAFF.stocker.hire - 30 && e.S.log.at(-1).why === 'wage' && e.S.stats.wages === 30, 'Lohn je volle Minute gebucht');
  // anteilig: Einstellung bei 0:30 → 15 $ bei 1:00
  const a = new Economy(Economy.fresh(21)); a.S.xp = xpFor(3); a.update(30); a.hire('stocker');
  ev = a.update(30);
  ok(ev.filter(x => x.type === 'wage').map(x => x.n).join() === '15', 'Lohn anteilig');
  // Schrittweite egal
  const b = new Economy(Economy.fresh(5)), c = new Economy(Economy.fresh(5));
  for (const x of [b, c]) { x.S.xp = xpFor(5); x.S.money = 20000; x.hire('stocker'); x.hire('fitter'); x.hire('trucker'); }
  b.update(613); for (let i = 0; i < 613 * 4; i++) c.update(.25);
  ok(b.S.stats.wages === c.S.stats.wages && b.S.money === c.S.money && b.S.stats.wages === 110 * 10, 'Lohn: Schrittweite egal (' + b.S.stats.wages + ')');
  // Streik bei Geld < 0, Lohn pausiert; endet bei Geld ≥ 0
  const s = new Economy(Economy.fresh(8)); s.S.xp = xpFor(3); s.hire('stocker'); s.S.money = 10;
  ev = s.update(60);
  ok(ev.some(x => x.type === 'wage' && x.n === 30) && ev.some(x => x.type === 'strike' && x.on) && s.S.money === -20 && !s.staffActive() && !s.staff()[0].active, 'Geld < 0 → Streik');
  ev = s.update(600);
  ok(!ev.some(x => x.type === 'wage') && s.S.money === -20 && s.S.stats.wages === 30, 'Im Streik kein Lohn (kein Bankrott-Zwang)');
  s.earn(100, 'x'); ev = s.update(.1);
  ok(ev.some(x => x.type === 'strike' && !x.on) && s.staffActive(), 'Streik endet bei Geld ≥ 0');
  ev = s.update(60);
  ok(ev.some(x => x.type === 'wage'), 'Lohn läuft wieder');
  ok(s.fire('stocker').ok && s.fire('stocker').err === 'none' && s.wagePerMin() === 0 && s.fire('x').err === 'unknown', 'fire');
  s.update(60); ev = s.update(300);
  ok(!ev.some(x => x.type === 'wage') && !ev.some(x => x.type === 'strike'), 'Nach Kündigung kein Lohn');
}

// ---------- Flotte: Reiseereignisse ----------
const fakeLoaded = (e, id, region = 'ironhall', pay = 1000) => { e.S.active.push({ id, client: 'blackridge', region, lines: [{ key: 'a:a9', mods: [], qty: 1 }], pay, xp: 40, exp: 0, station: 0, status: 'loaded' }); return id; };
// Fährt so lange (mit Zurücksetzen), bis das gewünschte Ereignis gewürfelt ist
function rollUntil(e, id, kind) {
  const tr = e.S.trucks[0];
  for (let i = 0; i < 500; i++) {
    const m = e.S.money, d = e.dispatch(0, [id]);
    if ((tr.ev?.kind || 'none') === kind) return d;
    Object.assign(tr, Economy.newTruck(0)); e.S.money = m;
  }
  return null;
}
{
  const e = new Economy(Economy.fresh(2024)), n = 2000, cnt = { none: 0, customs: 0, breakdown: 0, robbery: 0 };
  e.S.money = 1e9;
  const id = fakeLoaded(e, 5000);
  QUIET = true;
  for (let i = 0; i < n; i++) {
    const tr = e.S.trucks[0];
    e.dispatch(0, [id]);
    const k = tr.ev?.kind || 'none'; cnt[k]++;
    ok(tr.delay === (TRUCK_EVENTS.find(x => x.kind === k).delay), 'Verzögerung passt zum Ereignis');
    Object.assign(tr, Economy.newTruck(0));
  }
  QUIET = false;
  const dev = TRUCK_EVENTS.map(x => Math.abs(cnt[x.kind] / n - x.p));
  ok(dev.every(d => d <= .03), `Ereignis-Verteilung über ${n} Fahrten ±3 % (${TRUCK_EVENTS.map(x => x.kind + ' ' + (cnt[x.kind] / n * 100).toFixed(1) + '%').join(', ')})`);
  ok(TRUCK_EVENTS.find(x => x.kind === 'customs').delay === 30 && TRUCK_EVENTS.find(x => x.kind === 'breakdown').delay === 45 && near(TRUCK_EVENTS.reduce((s, x) => s + x.p, 0), 1), 'TRUCK_EVENTS wie AUSBAU.md');
}
{
  // Zoll: Hinfahrt +30 s, truckPhase reine Funktion der Zeit und monoton
  const e = new Economy(Economy.fresh(31));
  const id = fakeLoaded(e, 6001, 'nordmark');
  const d = rollUntil(e, id, 'customs'), tr = e.S.trucks[0], dur = REGIONS.nordmark.dist, t0 = tr.t0;
  ok(d && d.dur === dur && tr.delay === 30 && near(e.eta(tr).arrive, t0 + dur + 30) && near(e.eta(tr).back, t0 + 2 * dur + 30), 'Zoll: Ankunft/Rückkehr +30 s (eta)');
  const order = [], seen = new Set();
  let lastP = -1, mono = true, held = 0, evAt = null, arrAt = null, backAt = null, pAtArr = null;
  QUIET = true;
  for (let s = 0; s < 2 * dur + 60; s += .5) {
    const ph = e.truckPhase(tr);
    if (!seen.has(ph.phase)) { seen.add(ph.phase); order.push(ph.phase); }
    if (ph.phase === 'away') { if (ph.p < lastP - 1e-9) mono = false; lastP = ph.p; if (ph.hold) held += .5; }
    for (const x of e.update(.5)) {
      if (x.type === 'tripEvent') evAt = { x, t: e.S.time };
      if (x.type === 'truckArrived') { arrAt = e.S.time; pAtArr = e.truckPhase(tr).p; }
      if (x.type === 'truckBack') backAt = e.S.time;
    }
  }
  QUIET = false;
  ok(order.join() === 'leaving,away,arriving,dock' && mono, 'truckPhase mit Verzögerung: Reihenfolge + p monoton');
  ok(near(held, 30, .6) && evAt && evAt.x.kind === 'customs' && evAt.x.delay === 30 && near(evAt.t, t0 + dur / 2, .5), 'Halt 30 s auf halber Hinfahrt, Ereignis tripEvent customs');
  ok(near(arrAt, t0 + dur + 30, .5) && near(backAt, t0 + 2 * dur + 30, .5) && near(pAtArr, .5, .01), 'Ankunft/Rückkehr verschoben, p = 0,5 bei Ankunft');
  // reine Funktion: Zeit zurückstellen → gleiche Phase
  const g = new Economy(Economy.fresh(31)); const gid = fakeLoaded(g, 6001, 'nordmark'); rollUntil(g, gid, 'breakdown');
  const T = g.S.trucks[0], at = T.t0 + T.dur / 2 + 20;
  g.S.time = at; const p1 = JSON.stringify(g.truckPhase(T)); g.S.time = at + 50; g.truckPhase(T); g.S.time = at;
  ok(JSON.stringify(g.truckPhase(T)) === p1 && g.truckPhase(T).hold === 'breakdown' && T.delay === 45, 'Panne: +45 s, truckPhase reine Funktion der Zeit');
}
{
  // Überfall ohne Schutz: Ladung weg, Ruf-Abzug, Status lost
  const e = new Economy(Economy.fresh(41)); e.S.xp = xpFor(3) + 500;
  const id = fakeLoaded(e, 7001, 'ironhall', 2000);
  const m0 = e.S.money, xp0 = e.S.xp;
  const d = rollUntil(e, id, 'robbery');
  let ev = e.update(REGIONS.ironhall.dist * 3);
  const rob = ev.find(x => x.type === 'tripEvent'), arr = ev.find(x => x.type === 'truckArrived');
  ok(d && d.premium === 0 && rob && rob.kind === 'robbery' && rob.contracts[0].status === 'lost' && rob.value === 2000 && rob.refund === 0, 'Überfall: Ladung verloren, keine Erstattung');
  ok(!e.contract(id) && e.S.xp === xp0 - Math.round(40 * FAIL_XP) && e.S.money === m0 - d.fuel && arr.pay === 0 && e.S.stats.lost === 1 && e.S.stats.delivered === 0, 'Überfall: aus active entfernt, Ruf-Abzug, kein Erlös');
  ok(e.S.trucks[0].status === 'dock', 'Lkw kommt leer zurück');
  // Versicherung gekauft, aber Regel aus → keine Prämie
  const f = new Economy(Economy.fresh(41)); f.S.upgrades.insurance = true;
  const fid = fakeLoaded(f, 7002, 'ironhall', 2000);
  ok(f.insurePremium([fid]) === 0 && f.setRule('insure', true).ok && f.insurePremium([fid]) === 80 && f.ruleActive('insure'), 'Prämie 4 % nur mit Regel insure');
  const fm0 = f.S.money, fd = rollUntil(f, fid, 'robbery');
  ok(fd.premium === 80 && f.S.money === fm0 - fd.fuel - 80 && f.S.log.some(l => l.why === 'insurance' && l.n === -80), 'Prämie bei dispatch gebucht');
  ev = f.update(200);
  const fr = ev.find(x => x.type === 'tripEvent');
  ok(fr.refund === 1600 && f.S.money === fm0 - fd.fuel - 80 + 1600 && f.S.stats.refunds === 1600, 'Versichert: 80 % Erstattung');
  // Gepanzert: nie Überfall (400 Fahrten)
  const g = new Economy(Economy.fresh(43)); g.S.upgrades.armor = true; g.S.money = 1e9;
  const gid = fakeLoaded(g, 7003);
  let robs = 0, other = 0;
  for (let i = 0; i < 400; i++) { g.dispatch(0, [gid]); const k = g.S.trucks[0].ev?.kind; if (k === 'robbery') robs++; else if (k) other++; Object.assign(g.S.trucks[0], Economy.newTruck(0)); }
  ok(robs === 0 && other > 60, 'armor: kein Überfall (' + other + ' andere Ereignisse)');
  // Tutorial-Fahrt ohne Ereignis
  const h = new Economy(Economy.fresh(44)); const tut = h.offers()[0]; h.accept(tut.id, 0); h.setStatus(tut.id, 'loaded');
  ok(h.dispatch(0, [tut.id]).ok && h.S.trucks[0].ev === null && h.S.trucks[0].delay === 0, 'Tutorial-Fahrt ohne Ereignis');
}

// ---------- Großhandel: Mengenrabatt ----------
{
  const e = new Economy(Economy.fresh(51));
  const u = AMMO.a9.buy;
  ok(e.price('a:a9', 19) === 19 * u && e.price('a:a9', 20) === Math.round(20 * u * .92) && e.price('a:a9', 49) === Math.round(49 * u * .92) && e.price('a:a9', 50) === Math.round(50 * u * .85), 'price(): Rabatt ab 20 −8 %, ab 50 −15 %');
  ok(e.bulkOff(1) === 0 && e.bulkOff(20) === .08 && e.bulkOff(80) === .15 && e.price('a:a9') === u && Number.isNaN(e.price('x:y', 2)), 'bulkOff/price Grenzfälle');
  const m0 = e.S.money, r = e.order({ 'a:a9': 50, 'a:a12': 5 });
  ok(r.ok && r.order.total === e.price('a:a9', 50) + 5 * AMMO.a12.buy && e.S.money === m0 - r.order.total, 'order() mit Mengenrabatt je Ware');
}

// ---------- Software-Regeln ----------
{
  const e = new Economy(Economy.fresh(61));
  ok(e.setRule('bogus', {}).err === 'unknown' && e.setRule('autoDispatch', 5).err === 'value', 'setRule: Fehlerfälle');
  // Monteur nur für Aufträge: Standard an, ohne Software umschaltbar; alter Spielstand ohne Regel → an
  ok(e.rules().fitter.orders === true && e.setRule('fitter', { orders: false }).ok && e.rules().fitter.orders === false, 'Regel fitter.orders: Standard an, umschaltbar');
  { const old = Economy.fresh(62); delete old.rules.fitter; ok(new Economy(old).rules().fitter.orders === true, 'alter Spielstand ohne fitter-Regel: nur für Aufträge'); }
  ok(e.setRule('autoDispatch', { on: true, wait: 30 }).ok && e.rules().autoDispatch.wait === 30 && !e.shouldDispatch(1, 40), 'autoDispatch ohne sw_dispatch wirkungslos');
  e.S.upgrades.sw_dispatch = true;
  ok(e.shouldDispatch(1, 40) && !e.shouldDispatch(1, 10) && e.shouldDispatch(e.truckCap(), 0) && !e.shouldDispatch(0, 999), 'shouldDispatch: voll oder Wartezeit');
  ok(e.setRule('reorder', { 'a:a9': 10, 'w:nix': 1 }).err === 'unknown' && e.setRule('reorder', { 'a:a9': -2 }).err === 'value', 'reorder: Fehlerfälle');
  ok(e.setRule('reorder', { 'a:a9': 10, 'k:kestrel': 3, 'k:falcon': 2 }).ok && Object.keys(e.rules().reorder).length === 3, 'reorder gesetzt');
  ok(JSON.stringify(e.reorderNeeds({ 'a:a9': 4 })) === '{}', 'reorderNeeds ohne sw_reorder leer');
  e.S.upgrades.sw_reorder = true;
  ok(JSON.stringify(e.reorderNeeds({ 'a:a9': 4 })) === JSON.stringify({ 'a:a9': 6, 'k:kestrel': 3 }), 'reorderNeeds: Fehlmenge, gesperrte Ware ausgelassen');
  e.order({ 'a:a9': 6 });
  ok(JSON.stringify(e.reorderNeeds({ 'a:a9': 4, 'k:kestrel': 5 })) === '{}', 'reorderNeeds: Unterwegs zählt, Überbestand nichts');
  ok(e.setRule('reorder', { 'a:a9': 0 }).ok && !e.rules().reorder['a:a9'] && e.setRule('reorder', null).ok && !Object.keys(e.rules().reorder).length, 'reorder entfernen/leeren');
  // autoAcceptPick
  ok(e.autoAcceptPick([0]) === null, 'autoAcceptPick ohne sw_accept → null');
  e.S.upgrades.sw_accept = true;
  ok(e.autoAcceptPick([0]) === null, 'autoAcceptPick: Regel aus → null');
  e.setRule('accept', { on: true });
  const best = e.offers().reduce((a, o) => o.pay > a.pay ? o : a);
  ok(e.autoAcceptPick([0]) === best.id && e.autoAcceptPick(1) === best.id && e.autoAcceptPick([]) === null && e.autoAcceptPick(0) === null, 'autoAcceptPick: höchster Lohn, nur mit freiem Platz');
  e.setRule('accept', { minPay: 1e8 });
  ok(e.autoAcceptPick([0]) === null, 'Filter minPay');
  e.setRule('accept', { minPay: 0, clients: ['vance', 'nix'] });
  ok(e.rules().accept.clients.join() === 'vance' && e.autoAcceptPick([0]) === (e.offers().filter(o => o.client === 'vance').sort((a, b) => b.pay - a.pay)[0]?.id ?? null), 'Filter Kunden');
  e.setRule('accept', { clients: [], maxDist: REGIONS.ironhall.dist });
  const near1 = e.offers().filter(o => REGIONS[o.region].dist <= REGIONS.ironhall.dist).sort((a, b) => b.pay - a.pay)[0];
  ok(e.autoAcceptPick([1]) === (near1?.id ?? null), 'Filter Entfernung');
  ok(e.setRule('insure', 1).ok && e.rules().insure === true && !e.ruleActive('insure'), 'insure ohne insurance unwirksam');
}

// ---------- Regal-Etiketten ----------
{
  const e = new Economy(Economy.fresh(71));
  ok(e.setLabel('rack_1:slot_0_2', 'a:a9').ok && e.setLabel('rack_2:slot_1_0', 'a:a9').ok && e.setLabel('hrack_1:pal_2_1', 'k:kestrel').ok, 'setLabel');
  ok(e.labels()['rack_1:slot_0_2'] === 'a:a9' && e.slotsFor('a:a9').length === 2 && e.slotsFor('k:kestrel')[0] === 'hrack_1:pal_2_1', 'labels()/slotsFor');
  ok(e.setLabel('rack_1:slot_0_2', 'x:nix').err === 'unknown' && e.setLabel('', 'a:a9').err === 'slot', 'setLabel: Fehlerfälle');
  ok(e.setLabel('rack_1:slot_0_2', null).ok && !('rack_1:slot_0_2' in e.labels()) && e.slotsFor('a:a9').length === 1, 'Etikett entfernen');
  ok(JSON.stringify(new Economy(clone(e.S)).labels()) === JSON.stringify(e.labels()), 'Etiketten im Spielstand');
}

// ---------- Durchsatz ----------
{
  const e = new Economy(Economy.fresh(81));
  e.update(120); e.earn(600, 'delivery'); e.spend(100, 'order'); e.spend(1000, 'upgrade:x');
  ok(near(e.perMinute(), 600 * 60 / 120) && near(e.perMinute(true), 500 * 60 / 120), 'perMinute: Einnahmen / netto ohne Investitionen');
  e.update(400);
  ok(e.perMinute() === 0 && e.perMinute(true) === 0, 'perMinute: gleitend über 5 min');
}

// ---------- Alter Spielstand (v1) ----------
{
  const e = new Economy(Economy.fresh(91));
  const t = e.offers()[0]; e.accept(t.id, 0); e.setStatus(t.id, 'loaded'); e.dispatch(0, [t.id]); e.update(20);
  const old = clone(e.S);
  for (const k of ['staff', 'pay', 'strike', 'rules', 'labels', 'flow']) delete old[k];
  for (const k of ['wages', 'lost', 'refunds']) delete old.stats[k];
  for (const tr of old.trucks) { delete tr.delay; delete tr.ev; delete tr.insured; }
  old.v = 1; old.xp = xpFor(4);
  old.upgrades = { rack3: true, rack4: true, carry1: true, carry2: true, pack2: true, truck2: true, neon: true, express: true };
  const m = new Economy(clone(old));
  ok(m.S.v === SAVE_VERSION && SAVE_VERSION === 6, 'v1 → v6');
  { const { remapRackLabels, migrate } = await import('../js/save.js');
    const r = remapRackLabels({ 'rack_1:slot_0_0': 'a:a9', 'rack_1:slot_0_1': 'a:a45', 'rack_1:slot_0_2': 'a:a762', 'rack_2:slot_1_1': 'w:kestrel', 'shop:shop_slot_3': 'd:ice_p' });
    ok(r['rack_1:slot_0_0'] === 'a:a9' && r['rack_1:slot_0_1'] === 'a:a762' && !Object.values(r).includes('a:a45') && r['rack_2:slot_1_0'] === 'w:kestrel' && r['shop:shop_slot_3'] === 'd:ice_p' && !Object.keys(r).some(k => /slot_\d_2$/.test(k)), 'Regal-Etiketten 3 → 2 Fächer');
    const mg = migrate({ v: 3, eco: { labels: { 'rack_1:slot_2_2': 'm:comp' } } });
    ok(mg.v === 6 && mg.rackMig === 1 && mg.eco.labels['rack_1:slot_2_1'] === 'm:comp', 'migrate v3 → v6 (Regale neu einräumen)');
    // v5: Hallen-Umbau Vorschlag A – Galerie → Kistenlager Halle 2 (ohne Erstattung), Ware/Fahrzeuge nach dem Laden umsetzen
    const m5 = migrate({ v: 4, eco: { money: 1234, upgrades: { hall2: true, gallery: true, z_racks: true } } });
    ok(m5.v === 6 && m5.hallMig === 1 && m5.eco.upgrades.cratestore === true && !('gallery' in m5.eco.upgrades) && m5.eco.money === 1234 && m5.eco.upgrades.hall2, 'migrate v4 → v5: Galerie → Kistenlager, kein Geld zurück');
    const m6 = migrate({ v: 4, eco: { upgrades: { hall2: true } } });
    ok(m6.v === 6 && m6.hallMig === 1 && !m6.eco.upgrades.cratestore, 'migrate v4 → v5 ohne Galerie: kein Kistenlager geschenkt');
    // v6: eigene Pistolen-Aufsätze – alte Laser/Lampe/Kompensator/Langmagazin an Pistolen werden zu …_p, alter MP-Schalldämpfer supp_p → supp_s
    const m7 = migrate({ v: 5, eco: { labels: { 'rack_1:slot_0_0': 'w:vexp9|comp,laser', 'shop:shop_slot_1': 'k:hornet|supp_p', 'rack_2:slot_0_0': 'm:laser' } },
      items: [{ key: 'w:duke45', mods: ['light', 'extmag'] }, { key: 'w:falcon', mods: ['laser', 'comp'] }, { key: 'w:hornet', mods: ['supp_p'] }, { key: 'm:laser' }],
      orders: [{ wid: 'viper', mods: ['extmag', 'comp'] }], stock: { 'w:vexp9|light': 2 } });
    ok(m7.v === 6 && m7.eco.labels['rack_1:slot_0_0'] === 'w:vexp9|comp_p,laser_p' && m7.eco.labels['shop:shop_slot_1'] === 'k:hornet|supp_s' && m7.eco.labels['rack_2:slot_0_0'] === 'm:laser'
      && m7.items[0].mods.join() === 'extmag_p,light_p' && m7.items[1].mods.join() === 'laser,comp' && m7.items[2].mods.join() === 'supp_s' && !m7.items[3].mods
      && m7.orders[0].mods.join() === 'comp_p,extmag_p' && m7.stock['w:vexp9|light_p'] === 2 && !('w:vexp9|light' in m7.stock), 'migrate v5 → v6: Pistolen-Aufsätze …_p, MP-Schalldämpfer supp_s, lose Aufsätze bleiben ' + JSON.stringify(m7));
    { const { MODS, WEAPONS, fitsMod } = await import('../js/data.js'), bad = [];
      for (const [wid, w] of Object.entries(WEAPONS)) for (const [mid, m] of Object.entries(MODS)) if (fitsMod(wid, mid) && m.fits.includes('pistol') !== (w.cls === 'pistol')) bad.push(wid + '+' + mid);
      ok(!bad.length, 'Pistolen nehmen nur Pistolen-Aufsätze, Langwaffen keine ' + bad.join(' ')); }
    const e5 = new Economy(clone({ ...m5.eco, v: 4 }));
    ok(e5.has('cratestore') && !e5.has('gallery') && UPGRADES.cratestore?.need === 'hall2' && !UPGRADES.gallery, 'Kistenlager-Ausbau ersetzt die Galerie'); }
  ok(m.has('z_racks') && m.has('z_dock2') && m.has('z_showroom') && !m.has('z_workshop') && !m.has('z_dock3') && m.rackCount() === 4 && m.handCap() === 16, 'v1: Zonen ergänzt, Tragen nicht schlechter');
  ok(m.S.trucks.length === 2 && m.S.trucks[0].delay === 0 && m.S.trucks[0].ev === null && JSON.stringify(m.rules()) === JSON.stringify({ autoDispatch: { on: false, wait: 60 }, reorder: {}, accept: { on: false, minPay: 0, maxDist: 999, clients: [] }, insure: false, fitter: { orders: true } }), 'v1: Lkw/Regeln aufgefüllt');
  ok(JSON.stringify(m.labels()) === '{}' && m.staff().every(s => s.n === 0) && m.S.stats.wages === 0 && m.perMinute() === 0, 'v1: Etiketten/Personal/Statistik');
  const ev = m.update(400);
  ok(ev.some(x => x.type === 'truckArrived' && x.pay === t.pay) && ev.some(x => x.type === 'truckBack') && Number.isFinite(m.S.money), 'v1: Lkw unterwegs kommt an');
  const v2 = new Economy(clone(m.S)); v2.S.upgrades.bench2 = true; const v2b = new Economy(clone(v2.S));
  ok(!v2b.has('z_workshop') && v2b.benchCount() === 2, 'v2-Stand wird nicht erneut aufgefüllt');
}

// ---------- Labor-Waren (LABOR.md Abschnitt 1) ----------
{
  const SPEC_I = ['seeds', 'fert', 'reag_a', 'reag_b', 'cat', 'base', 'dye', 'bags', 'solv', 'spores', 'substr', 'syrup', 'flav', 'filler'], SPEC_B = ['haze', 'ice', 'pills', 'wax', 'caps', 'drops'],
    SPEC_D = ['haze', 'haze_p', 'ice', 'ice_p', 'pills', 'pills_p', 'wax', 'wax_p', 'caps', 'caps_p', 'drops', 'drops_p'];   // Labor 2.0: +6 Zutaten, +3 Sorten
  ok(INGREDIENT_IDS.join() === SPEC_I.join() && BATCH_IDS.join() === SPEC_B.join() && WARE_IDS.join() === SPEC_D.join(), 'Labor-Waren: ids wie LABOR.md');
  const LK = ALL_KEYS.filter(k => /^[ibd]:/.test(k));
  ok(LK.length === 32 && LK.every(k => ALL_KEYS.includes(k)), 'ALL_KEYS enthält i:/b:/d: (' + LK.length + ')');
  ok(LK.every(k => { const x = kindOf(k); return x.t === k[0] && x.lab && x.L > 0 && x.H > 0 && x.D > 0 && x.rest === 'flat' && Number.isInteger(x.hand) && x.hand >= 1 && x.buy > 0 && x.lvl >= 4; }), 'kindOf: Maße, hand, Preis, Stufe');
  ok(LK.every(k => fitsCrateOne(k)) && LK.every(k => { const f = footprint(k), x = kindOf(k); return f.fx === x.L && f.fz === x.D && f.fh === x.H; }), 'footprint liegend + passt in die Kiste');
  ok(LK.every(k => kindOf(k).buyable === (k[0] === 'i')), 'nur Zutaten bestellbar');
  ok(['d:haze', 'd:ice', 'd:pills'].every(k => footprint(k).fx * footprint(k).fz * footprint(k).fh < .001) && ['i:fert', 'i:reag_a', 'i:base'].every(k => kindOf(k).hand >= 2), 'Tütchen/Döschen klein, Kanister/Säcke schwerer');
  ok(WARE_IDS.every(w => valueOf('d:' + w) === WARES[w].sell && kindOf('d:' + w).buy < WARES[w].sell), 'valueOf(d:) = Grundpreis > Herstellkosten');
  ok(['haze', 'ice', 'pills'].every(w => WARES[w + '_p'].sell > WARES[w].sell && kindOf('d:' + w + '_p').prime && !kindOf('d:' + w).prime), 'Prime teurer als Standard');
  ok(kindOf('b:ice').buy === INGREDIENTS.reag_a.buy + INGREDIENTS.reag_b.buy + INGREDIENTS.cat.buy && kindOf('d:ice').buy === Math.round((kindOf('b:ice').buy + INGREDIENTS.bags.buy) / LAB_YIELD), 'Herstellkosten aus Rezept');
  const e = new Economy(Economy.fresh(501));
  e.S.xp = xpFor(5);
  ok(!e.unlocked('i:seeds') && !e.unlocked('d:ice') && !e.unlocked('b:haze'), 'ohne z_lab gesperrt');
  e.S.upgrades.z_lab = true;
  ok(e.unlocked('i:seeds') && e.unlocked('d:ice_p') && e.unlocked('b:pills'), 'mit z_lab + Stufe 5 frei');
  e.S.xp = xpFor(4);
  ok(e.unlocked('i:seeds') && e.unlocked('d:haze') && !e.unlocked('i:reag_a') && !e.unlocked('d:ice'), 'Stufe 4: nur Haze-Kette');
  ok(e.order({ 'b:ice': 1 }).err === 'notforsale' && e.order({ 'd:haze': 1 }).err === 'notforsale' && Number.isNaN(e.price('d:haze')) && e.order({ 'i:reag_a': 1 }).err === 'locked', 'b:/d: nicht bestellbar, Zutaten nach Stufe');
  const m0 = e.S.money, r = e.order({ 'i:seeds': 2, 'i:bags': 20 });
  ok(r.ok && r.order.total === 2 * INGREDIENTS.seeds.buy + Math.round(20 * INGREDIENTS.bags.buy * .92) && e.S.money === m0 - r.order.total, 'Zutaten: Bestellung mit Mengenrabatt');
  ok(e.update(DELIVERY_DELAY[0] + .1).some(x => x.type === 'delivery' && x.order.id === r.order.id), 'Zutaten: gleicher Lieferweg');
  ok(e.setLabel('lab_rack_1:slot_0_0', 'd:ice_p').ok && e.setLabel('lab_rack_1:slot_0_1', 'b:haze').ok, 'Etiketten für Labor-Ware');
  e.S.upgrades.sw_reorder = true;
  ok(e.setRule('reorder', { 'd:haze': 5 }).err === 'unknown' && e.setRule('reorder', { 'i:bags': 10 }).ok, 'Nachbestellen nur für bestellbare Ware');
}

// ---------- Laborrezepte ----------
{
  const e = new Economy(Economy.fresh(502));
  ok(LAB_STATIONS.join() === 'growbox,dryrack,reactor,press,packtable,extractor,shroom,mixer', 'Stationen');
  {   // Labor 2.0: Freischaltung über z_lab2, Helfer-Geräte, Strecken
    const x = new Economy(Economy.fresh(77)); x.S.xp = 1e6; x.S.upgrades.z_racks = x.S.upgrades.hall2 = x.S.upgrades.z_lab = true;
    ok(!x.unlocked('i:solv') && !x.unlocked('d:wax') && x.unlocked('d:ice'), 'Labor 2.0: neue Zutaten/Sorten erst mit z_lab2');
    x.S.upgrades.z_lab2 = true;
    ok(x.unlocked('i:solv') && x.unlocked('d:caps_p') && x.labResult('extractor', .5) === 'b:wax' && x.labResult('shroom', .5) === 'b:caps' && x.labResult('mixer', .5) === 'b:drops', 'Labor 2.0: Rezepte liefern wax/caps/drops');
    ok(x.labResult('mixer', .4, 'b:ice') === 'b:ice' && x.labResult('packtable', .75, 'b:wax') === 'd:wax' && x.packYield() === 5 && x.primeQ() === .8, 'Strecken behält die Art; ohne Helfer Prime ab 80 %, 5 Päckchen');
    x.S.upgrades.analyzer = x.S.upgrades.vacuum = true;
    ok(x.labResult('packtable', .75, 'b:wax') === 'd:wax_p' && x.packYield() === 6 && x.primeQ() === .72, 'Analysegerät: Prime ab 72 % · Vakuumierer: 6 Päckchen');
    ok(kindOf('b:wax').buy > kindOf('b:haze').buy * 2 && kindOf('d:wax').sell > kindOf('d:ice').sell && kindOf('d:caps').sell < kindOf('d:pills_p').sell, 'Labor 2.0: Herstellkosten/Preise plausibel');
  }
  ok(LAB_STATIONS.every(st => { const r = e.labRecipe(st); return r && r.dur > 0 && [r, ...Object.values(r.alt || {})].every(x => Object.keys(x.in).every(k => k === 'b:*' || (ALL_KEYS.includes(k) && (k[0] === 'i' || k[0] === 'b')))); }), 'Rezepte: Eingaben gültig, Dauer > 0');
  const rc = e.labRecipe('reactor'); rc.in['i:cat'] = 99;
  ok(LAB_RECIPES.reactor.in['i:cat'] === 1 && e.labRecipe('nix') === null, 'labRecipe liefert Kopie / null');
  ok(e.labResult('growbox', .5) === 'b:haze' && e.labResult('dryrack', .9) === 'b:haze' && e.labResult('reactor', .2) === 'b:ice' && e.labResult('press', 1) === 'b:pills', 'labResult: Zwischenprodukte');
  ok(e.labResult('packtable', .79, 'b:ice') === 'd:ice' && e.labResult('packtable', PRIME_Q, 'b:ice') === 'd:ice_p' && e.labResult('packtable', .95, 'b:pills') === 'd:pills_p' && e.labResult('packtable', .1, 'b:haze') === 'd:haze', 'Prime ab Qualität 0,8');
  ok(e.labResult('packtable', .9) === null && e.labResult('packtable', .9, 'd:ice') === null && e.labResult('nix', 1) === null, 'labResult: Fehlerfälle');
  ok(e.packYield() === 5 && LAB_YIELD === 5 && LAB_RECIPES.packtable.yield === 5, 'packYield 5');
  const h0 = e.heat(), n = e.noteLab('reactor');
  ok(n.ok && near(e.heat(), h0 + HEAT.lab.reactor) && e.S.stats.labBatches === 1 && e.noteLab('nix').err === 'unknown', 'noteLab: Hitze + Statistik');
}

// ---------- Hinterhofladen ----------
{
  const e = new Economy(Economy.fresh(503));
  e.S.xp = xpFor(5); e.S.money = 50000;
  ok(e.customerRate({ stockKinds: ['a:a9'] }) === 0 && e.sell('a:a9', 1).err === 'shop' && !e.shopOpen(), 'ohne Laden: keine Kundschaft, kein Verkauf');
  ok(e.buyUpgrade('shop').ok && e.shopOpen(), 'Laden gekauft');
  ok(e.shopSellable('w:vexp9') && e.shopSellable('w:hornet') && !e.shopSellable('w:kestrel') && !e.shopSellable('k:vexp9') && e.shopSellable('a:a9') && e.shopSellable('d:ice') && !e.shopSellable('i:bags') && !e.shopSellable('b:ice'), 'shopSellable: Pistolen, MP, Munition, Labor-Ware');
  ok(!e.shopKinds().some(k => k[0] === 'd') && e.shopKinds().includes('w:vexp9'), 'shopKinds ohne Labor: keine Drogen');
  e.S.upgrades.z_lab = true;
  ok(e.shopKinds().includes('d:ice_p'), 'shopKinds mit Labor');
  ok(e.shopPrice('d:ice') === WARES.ice.sell && e.shopPrice('w:vexp9') === valueOf('w:vexp9') && Number.isNaN(e.shopPrice('k:vexp9')), 'shopPrice = Grundpreis');
  ok(e.setShopPrice('d:ice', 1.23).f === 1.25 && e.shopPrice('d:ice') === Math.round(WARES.ice.sell * 1.25) && e.setShopPrice('d:ice', 9).f === 1.5 && e.setShopPrice('d:ice', .1).f === .7 && e.setShopPrice('d:ice', 'x').err === 'value' && e.setShopPrice('k:x', 1).err === 'unknown', 'setShopPrice: Raster 0,05, Grenzen 0,7–1,5');
  ok(e.setShopPrice('d:ice', 1).ok && !('d:ice' in e.S.shop.prices) && e.shopFactor('d:ice') === 1, 'Faktor 1 = Standard');
  const stock = ['d:ice', 'd:haze', 'a:a9', 'w:vexp9'], base = e.customerRate({ hour: 14, neon: false, stockKinds: stock });
  ok(base > 0 && e.customerRate({ hour: 14, neon: false, stockKinds: [] }) < base * .5, 'Kundschaft: Sortiment zählt');
  ok(e.customerRate({ hour: 19, neon: false, stockKinds: stock }) > base * 1.3 && e.customerRate({ hour: 8, neon: false, stockKinds: stock }) < base, 'abends mehr, morgens weniger');
  ok(near(e.customerRate({ hour: 14, neon: true, stockKinds: stock }), base * SHOP.neon), 'Leuchtschild ×1,35');
  ok(e.customerRate({ hour: 14, neon: false, stockKinds: stock.slice(0, 2), quality: 1 }) > e.customerRate({ hour: 14, neon: false, stockKinds: stock.slice(0, 2), quality: 0 }), 'Qualität zählt');
  for (const k of stock) e.setShopPrice(k, 1.4);
  ok(e.customerRate({ hour: 14, neon: false, stockKinds: stock }) < base * .6, 'hohe Preise → weniger Kundschaft');
  for (const k of stock) e.setShopPrice(k, 1);
  const a = new Economy(clone(e.S)), b = new Economy(clone(e.S));
  const ca = Array.from({ length: 40 }, () => a.rollCustomer({ stockKinds: stock })), cb = Array.from({ length: 40 }, () => b.rollCustomer({ stockKinds: stock }));
  ok(JSON.stringify(ca) === JSON.stringify(cb), 'rollCustomer deterministisch (Seed)');
  ok(ca.every(c => e.shopKinds().includes(c.want) && c.qty >= 1 && c.qty <= 3 && (c.want[0] !== 'w' || c.qty === 1) && c.patience >= 35 && c.patience <= 90 && c.sens >= .5 && c.sens <= 1.5 && c.maxF >= .95 && c.maxF <= 1.55), 'Kunde: Wunsch, Menge 1–3, Geduld, Empfindlichkeit');
  ok(ca.filter(c => stock.includes(c.want)).length >= 28 && ca.some(c => c.want[0] === 'd') && new Set(ca.map(c => c.id)).size === 40, 'Wunsch meist aus dem Sortiment');
  const m0 = e.S.money, r0 = e.streetRep(), h0 = e.heat(), s = e.sell('d:ice', 2);
  ok(s.ok && s.revenue === 2 * WARES.ice.sell && e.S.money === m0 + 2 * WARES.ice.sell && e.S.log.at(-1).why === 'shop' && e.streetRep() > r0 && near(e.heat(), h0 + 2 * HEAT.sell.d) && e.S.shop.sales === 2 && e.S.stats.drugsSold === 2, 'Verkauf: Geld, Straßenruf, Hitze');
  const h1 = e.heat(); e.sell('a:a9', 3);
  ok(e.heat() - h1 < 2 * HEAT.sell.d && e.S.stats.drugsSold === 2, 'Munition: kaum Hitze');
  e.setShopPrice('d:ice', 1.5);
  const picky = { want: 'd:ice', qty: 1, maxF: 1.2 }, m1 = e.S.money, r1 = e.streetRep(), ref = e.sell('d:ice', 1, null, picky);
  ok(!ref.ok && ref.refused && ref.err === 'price' && e.S.money === m1 && e.streetRep() < r1 && e.S.stats.shopRefused === 1, 'zu teuer → Ablehnung');
  ok(e.sell('d:ice', 1, null, { maxF: 1.5 }).ok && e.sell('d:ice', 0).err === 'value' && e.sell('k:vexp9', 1).err === 'unknown', 'Preisgrenze genau / Fehlerfälle');
  const r2 = e.streetRep(); e.shopMissed();
  ok(e.streetRep() === r2 - SHOP.repMiss && e.S.stats.shopMissed === 1, 'verpasster Kunde: Straßenruf sinkt');
  e.S.shop.streetRep = 99.9; e.sell('d:ice', 3, 1);
  ok(e.streetRep() === 100, 'Straßenruf ≤ 100');
  { // Umsatz heute: eigener Tageszähler (Logbuch hält nur LOG_MAX Einträge), Wechsel um Mitternacht, übersteht Speichern/Laden
    const g = new Economy(Economy.fresh(77)); g.S.upgrades.shop = true; g.S.xp = xpFor(5);
    ok(g.shopToday() === null, 'Umsatz heute: ohne Verkauf kein Zähler (Rückfall aufs Logbuch)');
    let sum = 0; for (let i = 0; i < 80; i++) { const r = g.sell('a:a9', 1); sum += r.revenue; g.update(1); }
    const h = new Economy(clone(g.S));
    ok(g.S.log.length <= 50 && g.shopToday() === sum && h.shopToday() === sum, `Umsatz heute nach 80 Verkäufen: ${h.shopToday()} (erwartet ${sum}), auch nach dem Laden`);
    h.update(dayStartAt(h.S.time) + DAY.period - h.S.time + 1);
    ok(h.shopToday() === 0 && dayAt(h.S.time) === dayAt(g.S.time) + 1, 'Umsatz heute: nach Mitternacht 0');
  }
  ok(e.hire('clerk').ok && e.staffCount('clerk') === 1, 'Verkäufer einstellbar (braucht shop)');
  const f = new Economy(Economy.fresh(504)); f.S.xp = xpFor(4);
  ok(f.hire('clerk').err === 'need', 'Verkäufer ohne Laden: need');
}

// ---------- Hitze / Razzia / Bestechung ----------
{
  const e = new Economy(Economy.fresh(505));
  e.S.heat = 50; e.update(60);
  ok(near(e.heat(), 50 - HEAT.decay), 'Hitze sinkt mit der Zeit (' + HEAT.decay + '/min)');
  e.update(3600);
  ok(e.heat() === 0, 'Hitze ≥ 0');
  e.S.heat = 69; let ev = e.update(.1);
  ok(!ev.some(x => x.type === 'heatWarn'), 'unter 70 keine Warnung');
  e.S.heat = 75; ev = e.update(.1);
  ok(ev.filter(x => x.type === 'heatWarn').length === 1 && e.update(1).every(x => x.type !== 'heatWarn'), 'Warnung ab 70 einmal');
  e.S.heat = 80; ev = e.update(600);
  ok(!ev.some(x => x.type === 'raid') && e.S.patrolAt === null, 'unter 90 keine Razzia');
  // Razzia: Bußgeld 10 %, Hitze danach 35
  const rr = new Economy(Economy.fresh(506)); rr.S.money = 100000; rr.S.heat = 100;
  ev = rr.update(600);
  const raid = ev.find(x => x.type === 'raid');
  ok(raid && raid.fine === 10000 && rr.S.money === 90000 && rr.S.stats.raids === 1 && rr.S.log.some(l => l.why === 'fine' && l.n === -10000), 'Razzia ab 90: Bußgeld 10 % (' + (raid?.at ?? '-') + ' s)');
  ok(raid && raid.at % HEAT.tick === 0 && rr.heat() < HEAT.raid && rr.S.raid.at === raid.at && !rr.S.raid.done, 'Razzia an Streifen-Takt, Hitze danach gesenkt');
  ok(rr.raidDone(4200).ok && rr.S.stats.seized === 4200 && rr.raidDone(1).err === 'none', 'raidDone meldet Beschlagnahme einmal');
  const L = new Economy(Economy.fresh(506)); L.S.money = 100000; L.S.heat = 100; L.S.upgrades.lawyer = true;
  ok(L.update(600).find(x => x.type === 'raid').fine === 5000, 'Anwalt halbiert das Bußgeld');
  // Häufigkeit über viele Seeds, Schrittweite egal
  let n = 0, first = [];
  for (let sd = 0; sd < 200; sd++) { const x = new Economy(Economy.fresh(sd)); x.S.heat = 95; const r = x.update(HEAT.tick + .01).find(y => y.type === 'raid'); if (r) n++; }
  const p = HEAT.raidP + HEAT.raidPPer * (95 - HEAT.decay * HEAT.tick / 60 - 90);
  ok(Math.abs(n / 200 - p) < .1, `Razzia-Chance je Streife ≈ ${(p * 100).toFixed(0)} % (${(n / 2).toFixed(0)} %)`);
  const g1 = new Economy(Economy.fresh(77)), g2 = new Economy(Economy.fresh(77));
  for (const g of [g1, g2]) { g.S.heat = 100; g.S.money = 5e4; }
  const e1 = g1.update(200).filter(x => x.type === 'raid'), e2 = []; for (let i = 0; i < 800; i++) e2.push(...g2.update(.25).filter(x => x.type === 'raid'));
  ok(JSON.stringify(e1) === JSON.stringify(e2) && near(g1.heat(), g2.heat(), 1e-6) && g1.S.money === g2.S.money, 'Razzia: Schrittweite egal');
  // Bestechung
  const bb = new Economy(Economy.fresh(507)); bb.S.money = 20000; bb.S.heat = 80;
  const cost = bb.bribeCost();
  ok(cost === Math.round((HEAT.bribe.base + HEAT.bribe.pct * 20000) / 100) * 100, 'bribeCost: Sockel + 1 % des Geldes');
  const br = bb.bribe();
  ok(br.ok && br.cost === cost && near(bb.heat(), 50) && bb.S.money === 20000 - cost && bb.S.stats.bribes === cost && bb.S.log.at(-1).why === 'bribe', 'Bestechung: −30 Hitze');
  const c2 = bb.bribeCost(), half = bb.bribe(c2 / 2);
  ok(half.ok && near(half.drop, 15) && bb.bribe(-5).err === 'value', 'halbe Summe → halbe Wirkung');
  bb.S.heat = 10; const big = bb.bribe(1e9);
  ok(big.ok && big.cost <= bb.bribeCost() + 1000 && bb.heat() === 0 && bb.bribe().err === 'none', 'nie mehr als nötig, Hitze ≥ 0');
  bb.S.heat = 50; bb.S.money = 10;
  ok(bb.bribe().err === 'money' && bb.heat() === 50, 'Bestechung ohne Geld');
  // Aufträge mit Labor-Ware erhöhen die Hitze bei Auslieferung
  const ct = new Economy(Economy.fresh(508));
  ct.S.active.push({ id: 990, client: 'velvet', region: 'ironhall', lines: [{ key: 'd:haze', mods: [], qty: 10 }], pay: 1200, xp: 30, exp: 0, station: 0, status: 'loaded' });
  ct.dispatch(0, [990]); Object.assign(ct.S.trucks[0], { ev: null, delay: 0 });
  const hb = ct.heat(); ct.update(REGIONS.ironhall.dist);
  ok(near(ct.heat(), hb + 10 * HEAT.contract) && ct.S.stats.drugsSold === 10, 'Auslieferung Labor-Ware: Hitze');
}

// ---------- Laufende Kosten ----------
{
  const e = new Economy(Economy.fresh(509));
  ok(e.costsPerHour() === 0 && e.update(COST_EVERY * 2).every(x => x.type !== 'costs'), 'ohne Ausbauten keine Miete');
  e.S.money = 1e6; e.S.xp = xpFor(5);
  for (const id of ['z_racks', 'z_workshop', 'z_dock2', 'hall2', 'z_lab', 'reactor', 'shop', 'shop_neon']) e.buyUpgrade(id);
  e.hire('stocker');
  const rent = RENT.z_racks + RENT.z_workshop + RENT.z_dock2 + RENT.hall2 + RENT.z_lab + RENT.shop, power = POWER.reactor + POWER.shop_neon;
  const cb = e.costBreakdown();
  ok(cb.rent === rent && cb.power === power && cb.wages === STAFF.stocker.wage * 60 && e.costsPerHour() === rent + power + cb.wages, `costBreakdown: Miete ${rent} + Strom ${power} + Lohn ${cb.wages} $/h`);
  const t0 = e.S.time, m0 = e.S.money, w0 = e.S.stats.wages;
  const ev = e.update(COST_EVERY - (t0 % COST_EVERY)), c = ev.filter(x => x.type === 'costs');
  const dtc = COST_EVERY - (t0 % COST_EVERY);
  ok(c.length === 1 && c[0].rent === Math.round(rent * dtc / 3600) && c[0].power === Math.round(power * dtc / 3600) && c[0].n === c[0].rent + c[0].power, 'Kosten je 5 Spielminuten anteilig gebucht');
  ok(e.S.log.some(l => l.why === 'rent') && e.S.log.some(l => l.why === 'power') && e.S.stats.rent === c[0].rent && e.S.money === m0 - c[0].n - (e.S.stats.wages - w0), 'Buchung rent/power + Statistik');
  const f = new Economy(clone(e.S)), g = new Economy(clone(e.S));
  f.update(3600); for (let i = 0; i < 3600 * 2; i++) g.update(.5);
  ok(f.S.money === g.S.money && f.S.stats.rent === g.S.stats.rent && f.S.stats.power === g.S.stats.power && Math.abs(f.S.stats.rent - e.S.stats.rent - rent) <= 1, 'Kosten: eine Stunde = Miete/h, Schrittweite egal');
  // Geld < 0: nichts läuft auf, nichts geht kaputt
  const n = new Economy(clone(e.S)); n.fire('stocker'); n.S.money = -100; n.S.costs = { rent: 0, power: 0, at: n.S.costs.at };
  n.update(3600);
  ok(n.S.money === -100 && n.S.stats.rent === e.S.stats.rent, 'im Minus keine Kosten (kein Bankrott-Zwang)');
  n.earn(5000, 'x'); n.update(COST_EVERY);
  ok(n.S.stats.rent > e.S.stats.rent, 'danach laufen Kosten wieder');
  ok(e.perMinute(true) < 0, 'Kosten im Netto-Durchsatz');
}

// ---------- Aufträge mit Labor-Ware ----------
{
  const e = new Economy(Economy.fresh(510)); e.S.xp = xpFor(5);
  QUIET = true;
  let drugOffers = 0, plain = 0;
  for (let i = 0; i < 300; i++) { const o = e.genOffer(); if (CLIENTS[o.client].drugs || o.lines.some(l => l.key[0] === 'd')) drugOffers++; else plain++; }
  ok(drugOffers === 0, 'ohne z_lab keine Labor-Kunden/-Zeilen');
  e.S.upgrades.z_lab = true;
  let bad = 0, mixed = 0, nd = 0, prime = 0;
  for (let i = 0; i < 600; i++) {
    const o = e.genOffer(), C = CLIENTS[o.client], d = o.lines.filter(l => l.key[0] === 'd');
    if (d.length && !C.drugs) bad++;
    if (C.drugs) { nd++; if (!d.length && !o.lines.some(l => l.key[0] === 'w')) bad++; if (d.length && o.lines.some(l => l.key[0] === 'w')) mixed++; }
    if (d.some(l => kindOf(l.key).prime)) prime++;
    if (!linesFit(o.lines) || !d.every(l => e.unlocked(l.key) && l.mods.length === 0 && l.qty >= 1) || o.pay <= o.lines.reduce((s, l) => s + kitCost(l), 0)) bad++;
  }
  QUIET = false;
  ok(bad === 0 && nd > 60 && mixed > 10 && prime > 10, `Labor-Kunden ab z_lab: ${nd}/600 Aufträge, ${mixed} gemischt mit Waffen, ${prime} mit Prime, alle passen in die Kiste`);
  ok(['velvet', 'ironsaints'].every(c => CLIENTS[c].need === 'z_lab' && CLIENTS[c].drugs), 'Kunden Velvet / Iron Saints');
}

// ---------- Uhrzeit (wie light.js) ----------
{
  const e = new Economy(Economy.fresh(511));
  ok(near(e.hour(), DAY.start) && near(hourAt(DAY.period), DAY.start, 1e-9) && near(e.tod(), (DAY.start - 6) / 14), 'Tageszeit: Start ' + DAY.start + ' Uhr, Periode ' + DAY.period + ' s');
  const hs = Array.from({ length: 1201 }, (_, i) => hourAt(i * DAY.period / 1200));
  let back = 0; for (let i = 1; i < hs.length; i++) { const d = (hs[i] - hs[i - 1] + 24) % 24; if (d > 1) back++; }
  ok(Math.min(...hs) < .1 && Math.max(...hs) > 23.9 && !back, 'Stunde läuft einmal rund 0–24 Uhr, nie rückwärts/springend');
  const nightT = hs.filter(h => h > DAY.dusk || h < DAY.dawn).length / hs.length;
  ok(Math.abs(nightT - (1 - DAY.dayFrac)) < .02, 'Nacht dauert ' + Math.round(nightT * 100) + ' % des Tages (schneller als der Tag)');
  ok(dayAt(0) === 0 && dayAt(dayStartAt(DAY.period * 1.5) + .01) === dayAt(DAY.period * 1.5) && hourAt(dayStartAt(DAY.period * 1.5) + .01) < .05, 'Tageszähler wechselt um Mitternacht');
  ok([0, 3, 21, 23].every(h => todAt((((h - DAY.start) + 48) % 24) * 0) >= 0) && todAt(0) >= 0 && todAt(0) <= 1, 'tod() bleibt 0…1');
}

// ---------- Großabnehmer (Ankauf ganzer Holzkisten) ----------
{
  const e = new Economy(Economy.fresh(77)), S = e.S;
  // Tageskurs: im Band, reine Funktion von Seed + Tag (wechselt um Mitternacht, nicht innerhalb des Tages), Zufallszähler unberührt
  const rc0 = S.rc, days = [];
  for (let d = 0; d < 30; d++) { S.time = dayStartAt(0) + (d + .5) * DAY.period; days.push([e.buyerRate('w'), e.buyerRate('a')]); }
  ok(days.every(([w, a]) => w >= BUYER.rate.w[0] - 1e-9 && w <= BUYER.rate.w[1] + 1e-9 && a >= BUYER.rate.a[0] - 1e-9 && a <= BUYER.rate.a[1] + 1e-9) && S.rc === rc0, 'Großabnehmer: Tageskurs im Band, ohne Zufallszähler');
  ok(new Set(days.map(d => d[0])).size >= 8 && new Set(days.map(d => d[1])).size >= 8, 'Großabnehmer: Kurs wechselt von Tag zu Tag');
  S.time = dayStartAt(0) + 3.2 * DAY.period; const r1 = e.buyerRate('w'); S.time += DAY.period * .3; const r2 = e.buyerRate('w');
  ok(r1 === r2 && new Economy(Economy.fresh(77)).buyerRate('w', S.time) === r2, 'Großabnehmer: gleicher Kurs am selben Tag, gleicher Seed → gleicher Kurs');
  // Preis: Einkaufspreis × Kurs (+10 % voll), immer unter Einkaufspreis; Mods zählen, andere Ware nicht
  const items = [{ key: 'w:vexp9', mods: ['reddot'] }, { key: 'w:vexp9', mods: [] }], base = 2 * WEAPONS.vexp9.buy + MODS.reddot.buy;
  const qp = e.buyerQuote('w', items, false), qf = e.buyerQuote('w', items, true);
  ok(qp.base === base && qp.pay === Math.round(base * e.buyerRate('w')) && near(qf.rate, qp.rate + BUYER.full, 1e-9) && qf.pay > qp.pay && qf.pay < base, `Großabnehmer: Preis ${qp.pay} $ / voll ${qf.pay} $ (Einkauf ${base} $)`);
  ok(e.buyerBase('a:a9') === AMMO.a9.buy && e.buyerBase('k:vexp9') === 0 && e.buyerBase('d:haze') === 0, 'Großabnehmer: nur fertige Waffen und Munition');
  ok(Math.max(...Object.values(BUYER.rate).map(r => r[1])) + BUYER.full < 1, 'Großabnehmer: bester Kurs + Bonus unter Einkaufspreis');
  // Fahrt nur zum Großabnehmer: kein Auftrag nötig, Halt 'buyer', Geld + Hitze bei Ankunft, kein „Auftrag bezahlt“, kein Ruf
  const f = new Economy(Economy.fresh(78)), F = f.S, tr = F.trucks[0]; F.time = 10;
  ok(!f.dispatch(0, [], null).ok && !f.dispatch(0, [], { pay: 0, n: 0 }).ok, 'Lkw ohne Auftrag und ohne Ankauf fährt nicht');
  let d;
  for (let i = 0; i < 500; i++) { const m = F.money; d = f.dispatch(0, [], { pay: 900, n: 6, w: 5, a: 1 }); if (!tr.ev) break; Object.assign(tr, Economy.newTruck(0)); F.money = m; }
  ok(d.ok && tr.dest === 'buyer' && tr.stops.join() === 'buyer' && tr.dur === BUYER.dist && d.fuel === f.fuelCost([], true) && tr.sale.pay === 900, `Ankauf-Fahrt: Ziel Großabnehmer, ${tr.dur} s, Sprit ${d.fuel} $`);
  const m0 = F.money, xp0 = F.xp, h0 = F.heat; F.heat = 10; let ev = [];
  for (let i = 0; i < 200 && tr.status !== 'dock'; i++) ev.push(...f.update(1));
  const bp = ev.find(x => x.type === 'buyerPaid');
  ok(bp && bp.pay === 900 && bp.n === 6 && !ev.some(x => x.type === 'truckArrived') && F.money === m0 + 900 && F.xp === xp0 && F.stats.buyerSold === 6 && F.stats.buyerRevenue === 900 && tr.sale === null && tr.status === 'dock', 'Ankauf-Fahrt: 900 $ bei Ankunft, keine Erfahrung, kein truckArrived');
  ok(F.log.some(l => l.why === 'buyer' && l.n === 900), 'Ankauf im Logbuch (why buyer)');
  // gemischt: Auftrag + Ankauf → beide Halte, Auftrag bezahlt wie immer, Ankauf extra
  const g = new Economy(Economy.fresh(79)), G = g.S, gt = G.trucks[0]; const gid = fakeLoaded(g, 8001, 'nordmark', 1500);
  for (let i = 0; i < 500; i++) { const m = G.money; d = g.dispatch(0, [gid], { pay: 400, n: 12, w: 0, a: 12 }); if (!gt.ev) break; Object.assign(gt, Economy.newTruck(0)); G.money = m; G.active.find(c => c.id === gid).status = 'loaded'; }
  ok(gt.stops.join() === 'nordmark,buyer' && gt.dest === 'nordmark' && gt.dur === Math.max(REGIONS.nordmark.dist, BUYER.dist) + 10, 'gemischt: Halte Region + Großabnehmer, Fahrzeit mit Extra-Halt');
  const gm = G.money; ev = []; for (let i = 0; i < 400 && gt.status !== 'dock'; i++) ev.push(...g.update(1));
  const ga = ev.find(x => x.type === 'truckArrived'), gb = ev.find(x => x.type === 'buyerPaid');
  ok(ga && ga.pay === 1500 && gb && gb.pay === 400 && G.money === gm + 1900 && G.stats.delivered === 1, 'gemischt: Auftrag 1500 $ + Ankauf 400 $');
  // Überfall: Ankauf-Ware weg, keine Erstattung, keine Zahlung
  const h = new Economy(Economy.fresh(80)), H = h.S, ht = H.trucks[0];
  for (let i = 0; i < 2000; i++) { const m = H.money; d = h.dispatch(0, [], { pay: 700, n: 5, w: 5, a: 0 }); if (ht.ev?.kind === 'robbery') break; Object.assign(ht, Economy.newTruck(0)); H.money = m; }
  const hm = H.money; ev = []; for (let i = 0; i < 200 && ht.status !== 'dock'; i++) ev.push(...h.update(1));
  const hr = ev.find(x => x.type === 'tripEvent');
  ok(ht.ev === null && hr?.kind === 'robbery' && hr.sale?.pay === 700 && hr.value === 700 && !ev.some(x => x.type === 'buyerPaid') && H.money === hm && H.stats.buyerLost === 5, 'Überfall: Ankauf-Ware verloren, kein Geld');
  // alter Stand ohne sale/Statistik → lädt
  const old = clone(Economy.fresh(81)); delete old.trucks[0].sale; delete old.stats.buyerSold;
  const o = new Economy(old);
  ok(o.S.trucks[0].sale === null && o.S.stats.buyerSold === 0 && o.S.stats.buyerRevenue === 0, 'alter Stand: Lkw ohne sale, Statistik ergänzt');
}
// ---------- Spielstand v2 → v3 ----------
{
  const e = new Economy(Economy.fresh(512));
  e.S.xp = xpFor(5); e.S.money = 30000; e.buyUpgrade('z_racks'); e.buyUpgrade('z_dock2'); e.update(130);
  const old = clone(e.S);
  for (const k of ['shop', 'heat', 'heatWarn', 'patrolAt', 'raid', 'costs']) delete old[k];
  for (const k of ['rent', 'power', 'shopSales', 'shopRevenue', 'shopMissed', 'shopRefused', 'drugsSold', 'labBatches', 'bribes', 'fines', 'raids', 'seized']) delete old.stats[k];
  old.v = 2;
  const m = new Economy(clone(old));
  ok(m.S.v === SAVE_VERSION && m.heat() === 0 && m.streetRep() === SHOP.rep0 && JSON.stringify(m.S.shop.prices) === '{}' && m.S.stats.rent === 0 && m.S.raid === null, 'v2 lädt: Laden/Hitze/Statistik aufgefüllt');
  ok(m.S.costs.at > m.S.time && m.S.costs.at % COST_EVERY === 0 && m.has('z_racks') && m.S.money === old.money, 'v2: Kosten ab jetzt, nichts verloren');
  const ev = m.update(COST_EVERY);
  ok(ev.some(x => x.type === 'costs') && Number.isFinite(m.S.money), 'v2: Kosten laufen');
  const r = new Economy(clone(m.S)); r.S.upgrades.shop = true; r.S.upgrades.z_lab = true; r.setShopPrice('d:ice', 1.2); r.S.heat = 44;
  const r2 = new Economy(clone(r.S));
  ok(JSON.stringify(r2.S) === JSON.stringify(r.S) && r2.shopFactor('d:ice') === 1.2 && r2.heat() === 44, 'JSON-Rundreise mit Laden/Hitze');
  const a = new Economy(clone(r.S)), b = new Economy(clone(r.S));
  for (const x of [a, b]) { x.rollCustomer({ stockKinds: ['d:ice'] }); x.sell('d:ice', 2); x.noteLab('reactor'); x.update(900); }
  ok(JSON.stringify(a.S) === JSON.stringify(b.S), 'Rundreise: gleicher Ablauf → gleicher Zustand');
}

// ---------- Determinismus / JSON-Rundreise / Zeitschritte ----------
function script(e) {
  const out = [];
  const step = (dt) => { for (const x of e.update(dt)) out.push(x.type + ':' + (x.offer?.id ?? x.id ?? x.order?.id ?? x.truck?.id ?? x.level)); };
  e.accept(e.offers()[1].id, 0);
  step(30);
  e.order({ 'k:kestrel': 1, 'a:a9': 2 });
  step(OFFER_LIFE + 40);
  const c = e.contracts()[0]; e.setStatus(c.id, 'loaded'); e.dispatch(0, [c.id]);
  step(400);
  return out;
}
{
  const a = new Economy(Economy.fresh(4242)), b = new Economy(Economy.fresh(4242));
  ok(JSON.stringify(a.offers()) === JSON.stringify(b.offers()), 'Gleicher Seed → gleiche Angebote');
  ok(JSON.stringify(new Economy(Economy.fresh(1)).offers()) !== JSON.stringify(new Economy(Economy.fresh(2)).offers()), 'Anderer Seed → andere Angebote');
  const ea = script(a), eb = script(b);
  ok(JSON.stringify(ea) === JSON.stringify(eb) && JSON.stringify(a.S) === JSON.stringify(b.S), 'Gleicher Ablauf → gleicher Zustand');
  // Rundreise mitten im Spiel
  const c = new Economy(Economy.fresh(77)); c.accept(c.offers()[0].id, 0); c.order({ 'k:kestrel': 2 }); c.update(5);
  const d = new Economy(clone(c.S));
  const x1 = script(c), x2 = script(d);
  ok(JSON.stringify(x1) === JSON.stringify(x2) && JSON.stringify(c.S) === JSON.stringify(d.S), 'JSON-Rundreise verhält sich gleich');
  ok(JSON.stringify(clone(c.S)) === JSON.stringify(c.S), 'Zustand ist reines JSON');
  // update in großen vs. kleinen Schritten
  const f = new Economy(Economy.fresh(31)), g = new Economy(Economy.fresh(31));
  f.update(1000); for (let i = 0; i < 4000; i++) g.update(.25);
  ok(f.offers().map(o => o.id).join() === g.offers().map(o => o.id).join() && near(f.S.time, g.S.time, 1e-6) && f.S.rc === g.S.rc, 'update: Schrittweite egal');
  // Alter/unvollständiger Spielstand
  const old = clone(f.S); delete old.refill; delete old.stats; delete old.log; old.offers = old.offers.slice(0, 1); old.v = 0;
  const h = new Economy(old); h.update(.1);
  ok(h.S.v === SAVE_VERSION && h.offers().length === OFFER_COUNT && h.S.stats.earned === 0, 'Migration alter Spielstand');
}

// ---------- Fuzz: 2000 Aufträge über alle Stufen ----------
{
  QUIET = true;
  let n = 0, bad = 0;
  const minMargin = { v: Infinity };
  for (let lvl = 1; lvl <= LEVELS.length; lvl++) {
    const e = new Economy(Economy.fresh(1000 + lvl));
    e.S.xp = xpFor(lvl);
    if (lvl >= 4) e.S.upgrades.z_lab = true;          // ab Stufe 4 mit Labor-Kunden
    for (let i = 0; i < 200; i++, n++) {
      const o = e.genOffer();
      const C = CLIENTS[o.client];
      const f0 = fail;
      ok(C && C.lvl <= lvl && C.regions.includes(o.region), 'Fuzz: Kunde/Region');
      ok(o.lines.length >= 1 && o.lines.length <= 4 && (o.lines.some(l => l.key[0] === 'w') || (C.drugs && o.lines.some(l => l.key[0] === 'd'))), 'Fuzz: 1–4 Zeilen, mind. eine Waffe (Labor-Kunden: oder Ware)');
      ok(o.lines.every(l => l.key[0] !== 'd' || (C.drugs && l.mods.length === 0)), 'Fuzz: Labor-Ware nur bei Labor-Kunden');
      ok(linesFit(o.lines), 'Fuzz: passt in eine Kiste');
      ok(o.lines.every(l => Number.isInteger(l.qty) && l.qty >= 1 && e.unlocked(l.key) && fitsCrateOne(l.key)), 'Fuzz: nur freigeschaltete Ware, Mengen ≥ 1');
      ok(o.lines.every(l => l.key[0] !== 'w' || l.mods.every(m => fitsMod(l.key.slice(2), m) && e.unlocked('m:' + m))), 'Fuzz: Mods passen zur Waffe');
      ok(o.lines.every(l => new Set(l.mods.map(m => MODS[m].slot)).size === l.mods.length && JSON.stringify(l.mods) === JSON.stringify([...l.mods].sort())), 'Fuzz: ein Mod je Halterung, sortiert');
      ok(o.lines.every(l => l.key[0] !== 'w' || C.classes.includes(WEAPONS[l.key.slice(2)].cls)), 'Fuzz: Waffenklasse des Kunden');
      ok(o.lines.every(l => l.key[0] !== 'a' || o.lines.some(w => w.key[0] === 'w' && 'a:' + WEAPONS[w.key.slice(2)].ammo === l.key)), 'Fuzz: Munition passt zum Kaliber');
      ok(o.lines.every(l => l.key[0] !== 'm' || o.lines.some(w => w.key[0] === 'w' && fitsMod(w.key.slice(2), l.key.slice(2)))), 'Fuzz: lose Mods passen zu einer Waffe');
      const cost = o.lines.reduce((s, l) => s + kitCost(l), 0);
      ok(o.pay > cost, 'Fuzz: Gewinn auf dem Bausatz-Weg');
      ok(o.pay % 10 === 0 && o.xp === Math.round(o.pay / 40) && o.exp === e.S.time + OFFER_LIFE, 'Fuzz: pay/xp/exp');
      minMargin.v = Math.min(minMargin.v, o.pay / cost);
      if (fail > f0) { bad++; if (bad < 4) console.log('  ', JSON.stringify(o)); }
    }
  }
  QUIET = false;
  ok(bad === 0, `Fuzz: ${n} Aufträge über alle Stufen fehlerfrei (min. Erlös/Einkauf ${minMargin.v.toFixed(2)})`);
}

// ---------- Wirtschafts-Simulation: Bot spielt 4 Stunden ----------
// Arbeitsmodell (Sekunden je Auftrag, Spieler arbeitet nacheinander, Personal parallel mit eigener Warteschlange):
//   Abladen/Einräumen 10 + 1,5 je Teil (belt ×0,6, sorter ×0,5) → Lagerist
//   Bausätze holen 8 je Waffe × Tragefaktor, montieren 22 (driver 14, air ½, assembler 3, bench2 ×0,75), Mods 8 (modjig ×0,6, modbot 1) → Monteur
//   In die Kiste 4 je Teil × Tragefaktor (packbot 1) → Packer;  Kiste schließen + zum Lkw 10 + 20 × Wagen (loader 6) → Fahrer
//   Tragefaktor = (6 / handCap)^0,6 × cart 0,85 × jack 0,85 × forklift 0,8. Personal arbeitet 15 % langsamer; im Streik macht der Spieler alles.
// Labor (ab Stufe 4, vor Aufträgen nur wenn keiner wartet, sonst alle 90 s ein Schritt): Growbox pflanzen 15 s / ernten 20 s (wächst 240 s, trocknet 60 s → 4 Bündel),
//   Reaktor 45 s, Presse 30 s, Packtisch 10 s; Qualität zufällig .55–1 (Prime ab .8). Laden: Kundschaft nach customerRate (Poisson),
//   Spieler bedient 8 s (Verkäufer sofort), wer länger als seine Geduld warten müsste, geht. Verkaufsbestand: Labor-Ware + Pistolen/Munition.
//   Hitze ≥ 85 → Bestechung, Razzia → Ware außerhalb des Verstecks weg (Versteck fasst 40 Einheiten).
const PLAN_BASE = ['carry1', 'z_racks', 'rack3', 'express', 'driver', 'carry2', 'z_workshop', 'bench2', 'cart', 'z_dock2', 'pack2', 'bigtruck', 'truck2', 'insurance', 'air',
  'carry3', 'modjig', 'jack', 'rack4', 'turbo', 'z_dock3', 'pack3', 'truck3', 'hall2',
  'staff:stocker', 'staff:fitter', 'belt', 'sw_dispatch', 'assembler', 'staff:trucker', 'staff:packer', 'sorter', 'armor', 'forklift', 'loader', 'modbot', 'packbot', 'heavytruck',
  'hrack1', 'hrack2', 'hrack3', 'hrack4', 'rack5', 'rack6', 'sw_reorder', 'sw_accept', 'cratestore', 'z_showroom', 'wall2', 'neon', 'z_range', 'range'];
const LAB_PLAN = { after: 'staff:fitter', first: ['z_lab', 'packtable', 'dryrack', 'growbox1', 'growbox2', 'shop', 'staff:clerk'], lateAfter: 'sorter', late: ['reactor', 'stash', 'press', 'lawyer', 'shop_neon', 'shop_case'] };
const PLAN = (() => { const p = [...PLAN_BASE]; p.splice(p.indexOf(LAB_PLAN.after) + 1, 0, ...LAB_PLAN.first); p.splice(p.indexOf(LAB_PLAN.lateAfter) + 1, 0, ...LAB_PLAN.late); return p; })();
const LABSHOP = new Set([...LAB_PLAN.first, ...LAB_PLAN.late]);
const MARKS = [30, 60, 120, 240];
const STASH_CAP = 40;
const SHOP_STOCK = { 'a:a9': 10, 'a:a45': 10, 'a:a12': 8, 'w:vexp9': 2, 'w:duke45': 2 };
const ING_TARGET = { 'i:seeds': 4, 'i:fert': 4, 'i:bags': 8, 'i:reag_a': 3, 'i:reag_b': 3, 'i:cat': 3, 'i:base': 3, 'i:dye': 3 };
function bot(seed, minutes = 240, auto = true, lab = true) {
  const e = new Economy(Economy.fresh(seed));
  const plan = PLAN.filter(p => (auto || (!p.startsWith('staff:') && UPGRADES[p].cat !== 'auto')) && (lab || !LABSHOP.has(p)));
  let rs = (seed * 2654435761) >>> 0;
  const rnd = () => { rs = (rs + 0x6D2B79F5) >>> 0; let t = rs; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const jobs = new Map();               // contractId → {order, arrived, ready}
  const buys = new Map();               // Bestellung (Zutaten/Ladenware) → Zeilen
  const inv = {}, batches = [];         // Lagerbestand (Zutaten, Ware, Ladenware); Zwischenprodukte [{key, q}]
  const boxes = [];                     // Growboxen: {phase: 'idle'|'grow'|'dry', until, q}
  const add = (k, n) => { inv[k] = (inv[k] || 0) + n; if (!inv[k]) delete inv[k]; };
  let busy = 0, lastLab = -1e9, invested = 0, hall2At = null, labAt = null, minMoney = Infinity, strikeS = 0, worked = 0, nJobs = 0, drugRev = 0, raids = 0, warns = 0;
  const sb = { stocker: 0, fitter: 0, packer: 0, trucker: 0 }, marks = {};
  let sane = true;
  const check = () => {
    const S = e.S;
    const nums = [S.money, S.xp, S.time, S.pay.acc, S.heat, S.costs.rent, S.costs.power, S.shop.streetRep, ...Object.values(S.stats), ...S.offers.flatMap(o => [o.pay, o.xp, ...o.lines.map(l => l.qty)])];
    if (nums.some(x => !Number.isFinite(x)) || S.xp < 0 || S.heat < 0 || S.heat > 100 || Object.values(S.stats).some(x => x < 0) || Object.values(inv).some(x => x < 0)) sane = false;
  };
  const opNet = () => e.S.stats.earned - (e.S.stats.spent - invested);      // Betriebsergebnis ohne Investitionen
  const coming = k => [...buys.values()].reduce((s, ls) => s + ls.reduce((a, l) => a + (l.key === k ? l.qty : 0), 0), 0);
  const drugUnits = () => Object.keys(inv).filter(k => k[0] === 'd').reduce((s, k) => s + inv[k], 0);
  for (let s = 0; s < minutes * 60; s++) {
    const now = e.S.time, L = e.level();
    const reserve0 = 2000 + 700 * L + e.costsPerHour() / 6;
    // Ausbauten der Reihe nach (gesperrte überspringen, auf das nächste sparen), Reserve für Einkauf + 10 min laufende Kosten
    for (const p of plan) {
      const isStaff = p.startsWith('staff:'), id = isStaff ? p.slice(6) : p;
      const u = isStaff ? e.staff().find(x => x.role === id) : e.upgradeList().find(x => x.id === id);
      if (isStaff ? u.n > 0 : u.owned) continue;
      if (u.locked || !u.needOk) continue;
      const cost = isStaff ? u.hire : u.cost, reserve = reserve0 + (isStaff ? 0 : 6 * e.wagePerMin());
      if (e.S.money >= cost + reserve) {
        const r = isStaff ? e.hire(id) : e.buyUpgrade(id);
        if (r.ok) {
          invested += cost;
          if (id === 'insurance') e.setRule('insure', true);
          if (id === 'hall2') hall2At = now / 60;
          if (id === 'z_lab') labAt = now / 60;
          if (id === 'shop') for (const k of ['d:haze', 'd:ice', 'd:pills']) e.setShopPrice(k, 1.1);
          if (/^growbox/.test(id)) boxes.push({ phase: 'idle', until: 0, q: 0 });
        }
      }
      break;
    }
    // Hitze: ab 85 bestechen (wenn bezahlbar)
    if (e.heat() >= 85 && e.S.money >= e.bribeCost() + reserve0) e.bribe();
    // Annehmen: freier Packplatz, bestes Verhältnis, bezahlbar; Labor-Ware nur aus dem Bestand (wird reserviert)
    const used = new Set(e.contracts().filter(c => c.status === 'open').map(c => c.station));
    const free = [...Array(e.packCount()).keys()].find(i => !used.has(i));
    if (free !== undefined) {
      const best = e.offers().filter(o => o.lines.every(l => l.key[0] !== 'd' || (inv[l.key] || 0) >= l.qty))
        .map(o => ({ o, cost: o.lines.reduce((a, l) => a + kitCost(l), 0) }))
        .filter(x => x.cost <= e.S.money - 100).sort((a, b) => (b.o.pay - b.cost) - (a.o.pay - a.cost))[0];
      if (best && e.accept(best.o.id, free).ok) for (const l of best.o.lines) if (l.key[0] === 'd') { add(l.key, -l.qty); drugRev += Math.round(valueOf(l.key) * l.qty * best.o.pay / best.o.lines.reduce((a, x) => a + valueOf(x.key, x.mods) * x.qty, 0)); }
    }
    // Bestellen: Bausätze + Mods + Munition (Labor-Ware kommt aus dem Bestand)
    for (const c of e.contracts()) {
      if (jobs.has(c.id)) continue;
      const cart = {};
      for (const l of c.lines) {
        if (l.key[0] === 'd') continue;
        const k = l.key[0] === 'w' ? 'k:' + l.key.slice(2) : l.key;
        cart[k] = (cart[k] || 0) + l.qty;
        for (const m of l.mods) cart['m:' + m] = (cart['m:' + m] || 0) + l.qty;
      }
      const r = Object.keys(cart).length ? e.order(cart) : { ok: true, order: null };
      if (r.ok) jobs.set(c.id, { order: r.order?.id ?? null, arrived: !r.order, ready: Infinity });
    }
    // Zutaten + Ladenware nachbestellen (Mindestbestand halb unterschritten → auffüllen)
    if (s % 10 === 0) {
      const cart = {};
      const want = { ...(e.has('shop') ? SHOP_STOCK : {}), ...(e.has('z_lab') ? ING_TARGET : {}) };
      for (const [k, n] of Object.entries(want)) {
        if (!e.unlocked(k)) continue;
        if (k[0] === 'i' && ((/seeds|fert/.test(k) && !boxes.length) || (/reag|cat/.test(k) && !e.has('reactor')) || (/base|dye/.test(k) && !e.has('press')))) continue;
        if ((inv[k] || 0) + coming(k) < n / 2) cart[k] = n;
      }
      if (Object.keys(cart).length && e.price !== undefined) {
        const total = Object.entries(cart).reduce((a, [k, n]) => a + e.price(k, n), 0);
        if (e.S.money - total > reserve0) { const r = e.order(cart); if (r.ok) buys.set(r.order.id, r.order.lines); }
      }
    }
    // Labor-Zug vor der Auftragsarbeit: wenn kein Auftrag wartet oder seit 60 s nichts im Labor passiert ist
    const waiting = [...jobs.values()].some(j => j.arrived && j.ready === Infinity);
    // Labor: Trocknen läuft von selbst; Spieler-Schritte nur, wenn er frei ist und kein Auftrag auf ihn wartet
    for (const b of boxes) if (b.phase === 'dry' && b.until <= now) { e.noteLab('dryrack'); for (let i = 0; i < LAB_RECIPES.dryrack.yield; i++) batches.push({ key: e.labResult('dryrack', b.q), q: Math.min(1, b.q + .1 * (rnd() - .5)) }); b.phase = 'idle'; }
    if (e.has('z_lab') && busy <= now && (!waiting || now - lastLab > 90) && drugUnits() < 80) {
      const b0 = busy;
      const q = () => .55 + .45 * rnd(), has = r => Object.entries(LAB_RECIPES[r].in).every(([k, n]) => (inv[k] || 0) >= n), use = r => { for (const [k, n] of Object.entries(LAB_RECIPES[r].in)) add(k, -n); };
      const ripe = boxes.find(b => b.phase === 'grow' && b.until <= now && e.has('dryrack')), empty = boxes.find(b => b.phase === 'idle');
      if (ripe) { busy = now + 20; e.noteLab('growbox'); Object.assign(ripe, { phase: 'dry', until: now + 10 + LAB_RECIPES.dryrack.dur }); }
      else if (e.has('packtable') && batches.length && (inv['i:bags'] || 0) >= 1) {
        const b = batches.shift(); add('i:bags', -1); busy = now + 10; e.noteLab('packtable'); add(e.labResult('packtable', b.q, b.key), e.packYield());
      }
      else if (empty && has('growbox')) { use('growbox'); busy = now + 15; Object.assign(empty, { phase: 'grow', until: now + 15 + LAB_RECIPES.growbox.dur, q: q() }); } else if (e.has('reactor') && has('reactor')) { use('reactor'); busy = now + 45; e.noteLab('reactor'); batches.push({ key: e.labResult('reactor', 0), q: q() }); }
      else if (e.has('press') && has('press')) { use('press'); busy = now + 30; e.noteLab('press'); batches.push({ key: e.labResult('press', 0), q: q() }); }
      if (busy !== b0) { lastLab = now; worked += busy - now; }
    }
    // Auftragsarbeit
    for (const [id, j] of jobs) {
      const c = e.contract(id);
      if (!c) { jobs.delete(id); continue; }
      if (j.arrived && j.ready === Infinity && busy <= now) {
        const H = x => e.has(x), act = r => e.staffActive(r);
        const items = [];
        let nW = 0, nM = 0, nI = 0;
        for (const l of c.lines) for (let q = 0; q < l.qty; q++) {
          nI += l.key[0] === 'd' ? .2 : 1;               // Tütchen: 5 je Griff
          if (l.key[0] === 'w') { nW++; e.noteBuilt(); for (const m of l.mods) { nM++; e.noteModded(); } }
          items.push({ key: l.key, mods: [...l.mods].reverse() });
        }
        if (!e.complete(id, items)) sane = false;
        const cf = Math.pow(6 / e.handCap(), .6) * (H('cart') ? .85 : 1) * (H('jack') ? .85 : 1) * (H('forklift') ? .8 : 1);
        const asm = H('assembler') ? 3 : (H('driver') ? 14 : 22) * (H('air') ? .5 : 1) * (H('bench2') ? .75 : 1);
        const part = {
          stocker: (10 + 1.5 * nI) * (H('belt') ? .6 : 1) * (H('sorter') ? .5 : 1),
          fitter: nW * (8 * cf + asm) + nM * (H('modbot') ? 1 : 8 * (H('modjig') ? .6 : 1)),
          packer: nI * (H('packbot') ? 1 : 4 * cf),
          trucker: H('loader') ? 6 : 10 + 20 * (H('cart') ? .8 : 1) * (H('jack') ? .85 : 1) * (H('forklift') ? .8 : 1),
        };
        let me = 0, ready = now;
        for (const r in part) {
          if (act(r)) { const st = Math.max(now, sb[r]); sb[r] = st + part[r] * 1.15; ready = Math.max(ready, sb[r]); } else me += part[r];
        }
        busy = now + me; worked += me; nJobs++;
        j.ready = Math.max(ready, busy);
      }
      if (j.ready <= now && c.status === 'open') { e.setStatus(id, 'sealed'); e.setStatus(id, 'loaded'); }
    }
    // Laden: Kundschaft (Poisson), bedienen oder verpassen
    if (e.has('shop')) {
      const stock = Object.keys(inv).filter(k => inv[k] > 0 && e.shopSellable(k));
      if (rnd() < e.customerRate({ stockKinds: stock }) / 60) {
        const cu = e.rollCustomer({ stockKinds: stock }), have = inv[cu.want] || 0;
        const clerk = e.staffActive('clerk'), wait = clerk ? 0 : Math.max(0, busy - now);
        if (!have || wait > cu.patience) e.shopMissed();
        else {
          const r = e.sell(cu.want, Math.min(have, cu.qty), null, cu);
          if (r.ok) { add(cu.want, -r.qty); if (cu.want[0] === 'd') drugRev += r.revenue; }
          if (!clerk) busy = Math.max(busy, now) + 8;
        }
      }
    }
    // Verschicken: Lkw am Tor, verladene Aufträge (bündeln bis truckCap oder 20 s gewartet)
    const loaded = e.contracts().filter(c => c.status === 'loaded' && !e.S.trucks.some(t => t.load.includes(c.id)));
    const tr = e.S.trucks.find(t => t.status === 'dock');
    if (tr && loaded.length && (loaded.length >= e.truckCap() || loaded.some(c => now - jobs.get(c.id).ready > 20))) {
      e.dispatch(tr.id, loaded.slice(0, e.truckCap()).map(c => c.id));
    }
    for (const x of e.update(1)) {
      if (x.type === 'delivery') {
        for (const j of jobs.values()) if (j.order === x.order.id) j.arrived = true;
        if (buys.has(x.order.id)) { for (const l of buys.get(x.order.id)) add(l.key, l.qty); buys.delete(x.order.id); }
      }
      if (x.type === 'heatWarn') warns++;
      if (x.type === 'raid') {
        // Beschlagnahme: Zwischenprodukte + Ware außerhalb des Verstecks (Versteck: die wertvollste Ware zuerst)
        raids++;
        let safe = e.has('stash') ? STASH_CAP : 0, value = 0;
        for (const k of Object.keys(inv).filter(k => k[0] === 'd').sort((a, b) => e.shopBase(b) - e.shopBase(a))) {
          const keep = Math.min(inv[k], safe); safe -= keep; value += (inv[k] - keep) * e.shopBase(k); inv[k] = keep; if (!keep) delete inv[k];
        }
        value += batches.reduce((a, b) => a + kindOf(b.key).buy, 0); batches.length = 0;
        e.raidDone(value);
      }
    }
    check();
    minMoney = Math.min(minMoney, e.S.money);
    if (e.S.strike) strikeS++;
    const min = (s + 1) / 60;
    if (MARKS.includes(min)) {
      const prev = marks[MARKS[MARKS.indexOf(min) - 1]] || { min: 0, op: 0, drug: 0 };
      marks[min] = { min, money: Math.round(e.S.money), lvl: e.level(), up: Object.keys(e.S.upgrades).length, staff: e.staffCount(), op: opNet(), drug: drugRev,
        rate: Math.round((opNet() - prev.op) / (min - prev.min)), drate: Math.round((drugRev - prev.drug) / (min - prev.min)), pm: Math.round(e.perMinute(true)), work: nJobs ? worked / nJobs : 0,
        heat: Math.round(e.heat()), cost: e.costsPerHour(), raids };
    }
  }
  return { e, marks, sane, hall2At, labAt, minMoney, strikeS, raids, warns, drugRev };
}
{
  const seeds = [101, 202, 303];
  const runs = seeds.map(sd => bot(sd)), plain = seeds.map(sd => bot(sd, 240, false)), nolab = seeds.map(sd => bot(sd, 240, true, false));
  for (const r of runs) {
    ok(r.sane, 'Bot: keine NaN/negativen Zähler, jede Kiste complete');
    ok(r.marks[60].money > 0 && r.marks[240].money > START_MONEY && r.marks[30].rate > 0 && r.marks[120].rate > r.marks[60].rate && r.marks[240].rate > r.marks[120].rate, 'Bot: Geld und Betriebsergebnis wachsen');
    ok(r.marks[120].lvl >= 4, 'Bot: Stufe ≥ 4 nach 2 h (' + r.marks[120].lvl + ')');
    ok(r.hall2At !== null && r.hall2At >= 80 && r.hall2At <= 160, 'Bot: hall2 nach ' + (r.hall2At ?? -1).toFixed(0) + ' min (Ziel 90–150)');
    ok(r.labAt !== null && r.labAt <= 120, 'Bot: Labor nach ' + (r.labAt ?? -1).toFixed(0) + ' min');
    ok(r.minMoney > -500 && r.strikeS < 120, `Bot: kein Bankrott (min. ${Math.round(r.minMoney)} $, Streik ${r.strikeS} s)`);
    ok(r.marks[240].staff === STAFF_IDS.filter(x => x !== 'chemist').length && ['belt', 'assembler', 'sorter', 'reactor', 'press', 'shop'].every(x => r.e.has(x)), 'Bot: Automaten, Labor, Laden + Personal nach 4 h');
    ok(r.e.S.stats.shopSales > 100 && r.e.S.stats.drugsSold > 200 && r.e.S.stats.labBatches > 100, `Bot: Laden/Labor laufen (${r.e.S.stats.shopSales} verkauft, ${r.e.S.stats.drugsSold} Einheiten Ware, ${r.e.S.stats.labBatches} Durchgänge)`);
    ok(r.e.S.stats.rent + r.e.S.stats.power > 50000, `Bot: laufende Kosten spürbar (${r.e.S.stats.rent + r.e.S.stats.power} $)`);
  }
  const avg = (rs, m, k) => rs.reduce((s, r) => s + r.marks[m][k], 0) / rs.length;
  ok(avg(runs, 240, 'rate') > avg(plain, 240, 'rate') * 1.1, `Automaten/Personal lohnen sich: ${Math.round(avg(runs, 240, 'rate'))} $/min gegen ${Math.round(avg(plain, 240, 'rate'))} $/min ohne (Std. 3–4)`);
  ok(avg(runs, 240, 'work') < avg(plain, 240, 'work'), `Arbeitszeit je Auftrag kürzer: ${avg(runs, 240, 'work').toFixed(0)} s gegen ${avg(plain, 240, 'work').toFixed(0)} s`);
  ok(avg(runs, 240, 'money') > avg(nolab, 240, 'money') * 1.03 && avg(runs, 120, 'rate') > avg(nolab, 120, 'rate'), `Drogen lohnen sich: ${Math.round(avg(runs, 240, 'money'))} $ gegen ${Math.round(avg(nolab, 240, 'money'))} $ ohne Labor/Laden nach 4 h`);
  ok(avg(runs, 240, 'money') < 650000, `Kein Reichtum-Explosion: Ø ${Math.round(avg(runs, 240, 'money'))} $ nach 4 h (vorher ~800 k)`);
  ok(runs.reduce((s, r) => s + r.raids + r.warns, 0) > 0 && runs.every(r => r.e.S.stats.bribes + r.e.S.stats.fines > 0), `Hitze bremst: ${runs.map(r => r.warns + ' Warn./' + r.raids + ' Razz./' + r.e.S.stats.bribes + ' $ Bestechung').join(', ')}`);
  console.log('\nBalance (Bot, 3 Seeds: Geld / Stufe / Betriebsergebnis $/min im Abschnitt (davon Labor-Ware) / Hitze / Kosten je Spielstunde inkl. Lohn / Razzien bis dahin):');
  const cell = m => `${String(m.money).padStart(7)} $ St.${String(m.lvl).padEnd(2)} ${String(m.rate).padStart(5)} $/min (${String(m.drate).padStart(4)}) H${String(m.heat).padStart(3)} ${String(m.cost).padStart(6)} $/h R${m.raids}`;
  for (const m of MARKS) console.log(`  ${String(m).padStart(3)} min: ` + runs.map(r => cell(r.marks[m])).join(' | '));
  console.log('  Vergleich nach 240 min: ohne Automaten/Personal ' + plain.map(r => r.marks[240].money + ' $').join(', ') + ' · ohne Labor/Laden ' + nolab.map(r => r.marks[240].money + ' $ (' + r.marks[240].rate + ' $/min)').join(', '));
  console.log('  hall2 nach: ' + runs.map(r => (r.hall2At ?? NaN).toFixed(0) + ' min').join(', ') + ' · Labor nach: ' + runs.map(r => (r.labAt ?? NaN).toFixed(0) + ' min').join(', ')
    + ' · Arbeit je Auftrag: ' + runs.map(r => r.marks[240].work.toFixed(0) + ' s').join(', ') + ' · Bußgelder: ' + runs.map(r => r.e.S.stats.fines + ' $').join(', ') + ' · beschlagnahmt: ' + runs.map(r => r.e.S.stats.seized + ' $').join(', '));
}

console.log(fail ? `\n${fail} FEHLER` : '\nRULES OK');
process.exit(fail ? 1 : 0);
