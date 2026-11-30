// Regeln der Spiellogik ohne Browser: node crate/tools/rules.mjs → endet mit RULES OK (sonst Exit-Code 1)
import { Economy, linesFit, kitCost, fitsCrateOne } from '../js/economy.js';
import {
  WEAPONS, MODS, AMMO, CLIENTS, REGIONS, LEVELS, UPGRADES, UPGRADE_IDS, UPGRADE_CATS, ZONES, STAFF, STAFF_IDS, needsOf, ALL_KEYS, kindOf, fitsMod, valueOf,
  TRUCK_EVENTS, TURBO_FACTOR, FAIL_XP, START_MONEY, OFFER_COUNT, OFFER_REFRESH, OFFER_LIFE, DELIVERY_DELAY, TRUCK_FUEL, SAVE_VERSION, HAND_CAP,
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
  ok(sl.length === ALL_KEYS.length && sl.find(x => x.key === 'w:falcon').locked && !sl.find(x => x.key === 'k:kestrel').locked && sl.find(x => x.key === 'k:kestrel').price === WEAPONS.kestrel.kit, 'shopList: Preise, gesperrt nach Stufe');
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
    'z_range', 'range', 'hall2', ...[1, 2, 3, 4, 5, 6, 7, 8].map(i => 'hrack' + i), 'gallery', 'carry1', 'carry2', 'carry3', 'cart', 'jack', 'forklift', 'express', 'driver', 'air', 'modjig',
    'belt', 'sorter', 'assembler', 'modbot', 'packbot', 'loader', 'sw_dispatch', 'sw_reorder', 'sw_accept', 'bigtruck', 'heavytruck', 'turbo', 'armor', 'insurance'];
  ok(SPEC.every(id => UPGRADES[id]) && UPGRADE_IDS.length === SPEC.length, 'Alle Ausbauten aus AUSBAU.md vorhanden (' + UPGRADE_IDS.length + ')');
  ok(UPGRADE_IDS.every(id => UPGRADE_CATS.includes(UPGRADES[id].cat) && UPGRADES[id].cost > 0 && UPGRADES[id].lvl >= 1), 'Ausbauten: cat/cost/lvl gültig');
  ok(UPGRADE_IDS.every(id => needsOf(id).every(n => UPGRADES[n] && UPGRADES[n].lvl <= UPGRADES[id].lvl)), 'Voraussetzungen existieren, nie höhere Stufe');
  const depth = (id, seen = new Set()) => { if (seen.has(id)) return Infinity; seen.add(id); return 1 + Math.max(0, ...needsOf(id).map(n => depth(n, new Set(seen)))); };
  ok(UPGRADE_IDS.every(id => Number.isFinite(depth(id))), 'Voraussetzungen ohne Kreis');
  ok(ZONES.every(z => UPGRADES[z]?.cat === 'hall') && STAFF_IDS.join() === 'stocker,fitter,packer,trucker', 'Zonen + Personal-ids');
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
  ok(e.staff().length === 4 && st.n === 1 && st.wage === STAFF.stocker.wage && st.active && e.wagePerMin() === 30 && e.staffActive() && e.staffActive('stocker') && !e.staffActive('packer'), 'staff(): Liste mit Lohn');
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
  ok(m.S.v === SAVE_VERSION && SAVE_VERSION === 2, 'v1 → v2');
  ok(m.has('z_racks') && m.has('z_dock2') && m.has('z_showroom') && !m.has('z_workshop') && !m.has('z_dock3') && m.rackCount() === 4 && m.handCap() === 16, 'v1: Zonen ergänzt, Tragen nicht schlechter');
  ok(m.S.trucks.length === 2 && m.S.trucks[0].delay === 0 && m.S.trucks[0].ev === null && JSON.stringify(m.rules()) === JSON.stringify({ autoDispatch: { on: false, wait: 60 }, reorder: {}, accept: { on: false, minPay: 0, maxDist: 999, clients: [] }, insure: false }), 'v1: Lkw/Regeln aufgefüllt');
  ok(JSON.stringify(m.labels()) === '{}' && m.staff().every(s => s.n === 0) && m.S.stats.wages === 0 && m.perMinute() === 0, 'v1: Etiketten/Personal/Statistik');
  const ev = m.update(400);
  ok(ev.some(x => x.type === 'truckArrived' && x.pay === t.pay) && ev.some(x => x.type === 'truckBack') && Number.isFinite(m.S.money), 'v1: Lkw unterwegs kommt an');
  const v2 = new Economy(clone(m.S)); v2.S.upgrades.bench2 = true; const v2b = new Economy(clone(v2.S));
  ok(!v2b.has('z_workshop') && v2b.benchCount() === 2, 'v2-Stand wird nicht erneut aufgefüllt');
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
    for (let i = 0; i < 200; i++, n++) {
      const o = e.genOffer();
      const C = CLIENTS[o.client];
      const f0 = fail;
      ok(C && C.lvl <= lvl && C.regions.includes(o.region), 'Fuzz: Kunde/Region');
      ok(o.lines.length >= 1 && o.lines.length <= 4 && o.lines.some(l => l.key[0] === 'w'), 'Fuzz: 1–4 Zeilen, mind. eine Waffe');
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
const PLAN = ['carry1', 'z_racks', 'rack3', 'express', 'driver', 'carry2', 'z_workshop', 'bench2', 'cart', 'z_dock2', 'pack2', 'bigtruck', 'truck2', 'insurance', 'air',
  'carry3', 'modjig', 'jack', 'rack4', 'turbo', 'z_dock3', 'pack3', 'truck3', 'hall2',
  'staff:stocker', 'staff:fitter', 'belt', 'sw_dispatch', 'assembler', 'staff:trucker', 'staff:packer', 'sorter', 'armor', 'forklift', 'loader', 'modbot', 'packbot', 'heavytruck',
  'hrack1', 'hrack2', 'hrack3', 'hrack4', 'rack5', 'rack6', 'sw_reorder', 'sw_accept', 'gallery', 'z_showroom', 'wall2', 'neon', 'z_range', 'range'];
const MARKS = [30, 60, 120, 240];
function bot(seed, minutes = 240, auto = true) {
  const e = new Economy(Economy.fresh(seed));
  const plan = PLAN.filter(p => auto || (!p.startsWith('staff:') && UPGRADES[p].cat !== 'auto'));
  const jobs = new Map();               // contractId → {order, arrived, ready}
  let busy = 0, invested = 0, hall2At = null, minMoney = Infinity, strikeS = 0, worked = 0, nJobs = 0;
  const sb = { stocker: 0, fitter: 0, packer: 0, trucker: 0 }, marks = {};
  let sane = true;
  const check = () => {
    const S = e.S;
    const nums = [S.money, S.xp, S.time, S.pay.acc, ...Object.values(S.stats), ...S.offers.flatMap(o => [o.pay, o.xp, ...o.lines.map(l => l.qty)])];
    if (nums.some(x => !Number.isFinite(x)) || S.xp < 0 || Object.values(S.stats).some(x => x < 0)) sane = false;
  };
  const opNet = () => e.S.stats.earned - (e.S.stats.spent - invested);      // Betriebsergebnis ohne Investitionen
  for (let s = 0; s < minutes * 60; s++) {
    const now = e.S.time, L = e.level();
    // Ausbauten der Reihe nach (gesperrte überspringen, auf das nächste sparen), Reserve für Einkauf
    for (const p of plan) {
      const isStaff = p.startsWith('staff:'), id = isStaff ? p.slice(6) : p;
      const u = isStaff ? e.staff().find(x => x.role === id) : e.upgradeList().find(x => x.id === id);
      if (isStaff ? u.n > 0 : u.owned) continue;
      if (u.locked || !u.needOk) continue;
      const cost = isStaff ? u.hire : u.cost, reserve = 2000 + 700 * L + (isStaff ? 0 : 6 * e.wagePerMin());
      if (e.S.money >= cost + reserve) {
        const r = isStaff ? e.hire(id) : e.buyUpgrade(id);
        if (r.ok) { invested += cost; if (id === 'insurance') e.setRule('insure', true); if (id === 'hall2') hall2At = now / 60; }
      }
      break;
    }
    // Annehmen: freier Packplatz, bestes Verhältnis, bezahlbar
    const used = new Set(e.contracts().filter(c => c.status === 'open').map(c => c.station));
    const free = [...Array(e.packCount()).keys()].find(i => !used.has(i));
    if (free !== undefined) {
      const best = e.offers().map(o => ({ o, cost: o.lines.reduce((a, l) => a + kitCost(l), 0) }))
        .filter(x => x.cost <= e.S.money - 100).sort((a, b) => (b.o.pay - b.cost) - (a.o.pay - a.cost))[0];
      if (best) e.accept(best.o.id, free);
    }
    // Bestellen: Bausätze + Mods + Munition
    for (const c of e.contracts()) {
      if (jobs.has(c.id)) continue;
      const cart = {};
      for (const l of c.lines) {
        const k = l.key[0] === 'w' ? 'k:' + l.key.slice(2) : l.key;
        cart[k] = (cart[k] || 0) + l.qty;
        for (const m of l.mods) cart['m:' + m] = (cart['m:' + m] || 0) + l.qty;
      }
      const r = e.order(cart);
      if (r.ok) jobs.set(c.id, { order: r.order.id, arrived: false, ready: Infinity });
    }
    // Arbeiten
    for (const [id, j] of jobs) {
      const c = e.contract(id);
      if (!c) { jobs.delete(id); continue; }
      if (j.arrived && j.ready === Infinity && busy <= now) {
        const H = x => e.has(x), act = r => e.staffActive(r);
        const items = [];
        let nW = 0, nM = 0, nI = 0;
        for (const l of c.lines) for (let q = 0; q < l.qty; q++) {
          nI++;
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
    // Verschicken: Lkw am Tor, verladene Aufträge (bündeln bis truckCap oder 20 s gewartet)
    const loaded = e.contracts().filter(c => c.status === 'loaded' && !e.S.trucks.some(t => t.load.includes(c.id)));
    const tr = e.S.trucks.find(t => t.status === 'dock');
    if (tr && loaded.length && (loaded.length >= e.truckCap() || loaded.some(c => now - jobs.get(c.id).ready > 20))) {
      e.dispatch(tr.id, loaded.slice(0, e.truckCap()).map(c => c.id));
    }
    for (const x of e.update(1)) if (x.type === 'delivery') for (const j of jobs.values()) if (j.order === x.order.id) j.arrived = true;
    check();
    minMoney = Math.min(minMoney, e.S.money);
    if (e.S.strike) strikeS++;
    const min = (s + 1) / 60;
    if (MARKS.includes(min)) {
      const prev = marks[MARKS[MARKS.indexOf(min) - 1]] || { min: 0, op: 0 };
      marks[min] = { min, money: Math.round(e.S.money), lvl: e.level(), up: Object.keys(e.S.upgrades).length, staff: e.staffCount(), op: opNet(),
        rate: Math.round((opNet() - prev.op) / (min - prev.min)), pm: Math.round(e.perMinute(true)), work: nJobs ? worked / nJobs : 0 };
    }
  }
  return { e, marks, sane, hall2At, minMoney, strikeS };
}
{
  const seeds = [101, 202, 303];
  const runs = seeds.map(sd => bot(sd)), plain = seeds.map(sd => bot(sd, 240, false));
  for (const r of runs) {
    ok(r.sane, 'Bot: keine NaN/negativen Zähler, jede Kiste complete');
    ok(r.marks[60].money > 0 && r.marks[240].money > START_MONEY && r.marks[30].rate > 0 && r.marks[120].rate > r.marks[60].rate && r.marks[240].rate > r.marks[120].rate, 'Bot: Geld und Betriebsergebnis wachsen');
    ok(r.marks[120].lvl >= 4, 'Bot: Stufe ≥ 4 nach 2 h (' + r.marks[120].lvl + ')');
    ok(r.hall2At !== null && r.hall2At >= 80 && r.hall2At <= 160, 'Bot: hall2 nach ' + (r.hall2At ?? -1).toFixed(0) + ' min (Ziel 90–150)');
    ok(r.minMoney > -500 && r.strikeS < 120, `Bot: kein Bankrott (min. ${Math.round(r.minMoney)} $, Streik ${r.strikeS} s)`);
    ok(r.marks[240].staff === 4 && ['belt', 'assembler', 'sorter'].every(x => r.e.has(x)), 'Bot: Automaten + Personal nach 4 h');
  }
  const avg = (rs, m, k) => rs.reduce((s, r) => s + r.marks[m][k], 0) / rs.length;
  ok(avg(runs, 240, 'rate') > avg(plain, 240, 'rate') * 1.1, `Automaten/Personal lohnen sich: ${Math.round(avg(runs, 240, 'rate'))} $/min gegen ${Math.round(avg(plain, 240, 'rate'))} $/min ohne (Std. 3–4)`);
  ok(avg(runs, 240, 'work') < avg(plain, 240, 'work'), `Arbeitszeit je Auftrag kürzer: ${avg(runs, 240, 'work').toFixed(0)} s gegen ${avg(plain, 240, 'work').toFixed(0)} s`);
  console.log('\nBalance (Bot, 3 Seeds: Geld / Stufe / Ausbauten + Personal / Betriebsergebnis $/min im Abschnitt; Spalte 4: ohne Automaten/Personal):');
  const cell = m => `${String(m.money).padStart(8)} $ St.${m.lvl} ${String(m.up).padStart(2)}+${m.staff} ${String(m.rate).padStart(5)} $/min`;
  for (const m of MARKS) console.log(`  ${String(m).padStart(3)} min: ` + runs.map(r => cell(r.marks[m])).join(' | ') + '  ‖ ' + cell(plain[0].marks[m]));
  console.log('  hall2 gekauft nach: ' + runs.map(r => (r.hall2At ?? NaN).toFixed(0) + ' min').join(', ') + '  · Arbeit je Auftrag (Spieler, Mittel): ' + runs.map(r => r.marks[240].work.toFixed(0) + ' s').join(', ') + ' ‖ ohne: ' + plain.map(r => r.marks[240].work.toFixed(0) + ' s').join(', '));
}

console.log(fail ? `\n${fail} FEHLER` : '\nRULES OK');
process.exit(fail ? 1 : 0);
