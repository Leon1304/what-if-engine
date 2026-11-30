// Regeln der Spiellogik ohne Browser: node crate/tools/rules.mjs → endet mit RULES OK (sonst Exit-Code 1)
import { Economy, linesFit, kitCost, fitsCrateOne } from '../js/economy.js';
import {
  WEAPONS, MODS, CLIENTS, REGIONS, LEVELS, UPGRADES, ALL_KEYS, kindOf, fitsMod, valueOf,
  START_MONEY, OFFER_COUNT, OFFER_REFRESH, OFFER_LIFE, DELIVERY_DELAY, TRUCK_FUEL, SAVE_VERSION, HAND_CAP,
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

// ---------- Ausbauten ----------
{
  const e = new Economy(Economy.fresh(9));
  ok(e.buyUpgrade('rack4').err === 'level' && e.buyUpgrade('nope').err === 'unknown', 'Upgrade: Stufe/unbekannt');
  e.S.xp = xpFor(2);
  ok(e.buyUpgrade('rack4').err === 'need', 'Upgrade: Voraussetzung');
  const m0 = e.S.money;
  ok(e.buyUpgrade('rack3').ok && e.S.money === m0 - UPGRADES.rack3.cost && e.rackCount() === 3, 'rack3 gekauft, Kosten');
  ok(e.buyUpgrade('rack3').err === 'owned', 'Doppelkauf');
  e.S.money = 1e6; e.S.xp = xpFor(5);
  for (const id of ['rack4', 'rack5', 'rack6', 'carry1', 'carry2', 'express', 'bench2', 'pack2', 'pack3', 'wall2', 'bigtruck', 'truck2']) ok(e.buyUpgrade(id).ok, 'Upgrade ' + id);
  ok(e.rackCount() === 6 && e.handCap() === HAND_CAP[2] && e.deliveryDelay() === DELIVERY_DELAY[1] && e.benchCount() === 2 && e.packCount() === 3 && e.wallCount() === 2 && e.truckCap() === 4, 'Ausbau-Werte');
  ok(e.S.trucks.length === 2 && e.S.trucks[1].id === 1 && e.S.trucks[1].bay === 1 && e.S.trucks[1].status === 'dock', 'truck2 legt Lkw an');
  ok(e.buyUpgrade('truck3').ok && e.S.trucks.length === 3 && e.truckCount() === 3, 'truck3 → 3 Lkw');
  e.S.money = 10;
  const u = e.upgradeList().find(x => x.id === 'neon');
  ok(u && !u.owned && !u.locked && u.needOk && e.buyUpgrade('neon').err === 'money', 'Upgrade: zu wenig Geld');
  ok(e.upgradeList().find(x => x.id === 'rack6').owned, 'upgradeList owned');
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

// ---------- Wirtschafts-Simulation: Bot spielt 2 Stunden ----------
function bot(seed, minutes = 120) {
  const e = new Economy(Economy.fresh(seed));
  const jobs = new Map();               // contractId → {order, arrived, ready, items}
  let busy = 0;                         // Arbeiter belegt bis (Spielzeit)
  const marks = {}, BUY = ['pack2', 'express', 'bigtruck', 'bench2', 'pack3', 'truck2', 'carry1', 'truck3'];
  let sane = true;
  const check = () => {
    const S = e.S;
    const nums = [S.money, S.xp, S.time, ...Object.values(S.stats), ...S.offers.flatMap(o => [o.pay, o.xp, ...o.lines.map(l => l.qty)])];
    if (nums.some(x => !Number.isFinite(x)) || S.money < 0 || S.xp < 0 || Object.values(S.stats).some(x => x < 0)) sane = false;
  };
  for (let s = 0; s < minutes * 60; s++) {
    const now = e.S.time;
    // Ausbauten mit Reserve
    for (const id of BUY) { const u = e.upgradeList().find(x => x.id === id); if (!u.owned && !u.locked && u.needOk && e.S.money > u.cost + 2500) { e.buyUpgrade(id); break; } }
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
    // Arbeiten wie ein Mensch: tragen + montieren 35 s/Waffe, 8 s/Mod, 6 s je anderem Teil, 30 s je Kiste (verschließen, zum Lkw); 2. Werkbank +40 %
    for (const [id, j] of jobs) {
      const c = e.contract(id);
      if (!c) { jobs.delete(id); continue; }
      if (j.arrived && j.ready === Infinity && busy <= now) {
        let w = 30;
        const items = [];
        for (const l of c.lines) for (let q = 0; q < l.qty; q++) {
          if (l.key[0] === 'w') { e.noteBuilt(); w += 35; for (const m of l.mods) { e.noteModded(); w += 8; } } else w += 6;
          items.push({ key: l.key, mods: [...l.mods].reverse() });
        }
        if (!e.complete(id, items)) sane = false;
        busy = now + w / (e.benchCount() > 1 ? 1.4 : 1);
        j.ready = busy;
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
    const min = (s + 1) / 60;
    if ([30, 60, 120].includes(min)) marks[min] = { money: Math.round(e.S.money), lvl: e.level(), xp: e.S.xp, delivered: e.S.stats.delivered, up: Object.keys(e.S.upgrades).length };
  }
  return { e, marks, sane };
}
{
  const runs = [1, 2, 3].map(sd => bot(sd * 101));
  for (const r of runs) {
    ok(r.sane, 'Bot: keine NaN/negativen Werte, jede Kiste complete');
    ok(r.marks[120].money + 0 > START_MONEY && r.marks[60].money + 0 > 0, 'Bot: Geld wächst');
    ok(r.marks[120].lvl >= 4, 'Bot: Stufe ≥ 4 nach 2 h (' + r.marks[120].lvl + ')');
  }
  console.log('\nBalance (Bot, 3 Seeds: Geld / Stufe / gelieferte Aufträge / Ausbauten):');
  for (const m of [30, 60, 120]) console.log(`  ${String(m).padStart(3)} min: ` + runs.map(r => `${String(r.marks[m].money).padStart(7)} $  St. ${r.marks[m].lvl}  ${String(r.marks[m].delivered).padStart(3)} Aufträge  ${r.marks[m].up} Ausb.`).join('  |  '));
}

console.log(fail ? `\n${fail} FEHLER` : '\nRULES OK');
process.exit(fail ? 1 : 0);
