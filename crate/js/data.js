// Crate & Caliber – Spieldaten (rein, ohne Three.js; läuft auch in Node für die Tests).
// Alle Namen sind erfunden. Die ids sind zugleich die Objektnamen in den GLBs (w_<id>, mod_<id>, ammo_<id>, siehe crate/ASSETS.md).
// L = Länge in m (für Ablage/Kisten), hand = Platz in der Hand, buy = Preis komplett, kit = Preis Bausatz (Montage an der Werkbank).

export const CLASSES = ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy'];

export const WEAPONS = {
  // ---------- Pistolen ----------
  vexp9:     { name: 'Vex P9',        cls: 'pistol',    ammo: 'a9',   L: .19, H: .14, D: .035, buy: 190,  kit: 120,  lvl: 1, mounts: ['optic', 'muzzle', 'side', 'mag'] },
  duke45:    { name: 'Duke 45',       cls: 'pistol',    ammo: 'a45',  L: .22, H: .14, D: .035, buy: 240,  kit: 150,  lvl: 1, mounts: ['muzzle', 'side', 'mag'] },
  hammer357: { name: 'Hammer .357',   cls: 'pistol',    ammo: 'a357', L: .27, H: .15, D: .045, buy: 310,  kit: 200,  lvl: 2, mounts: ['optic'], nomag: true },
  viper:     { name: 'Viper MP',      cls: 'pistol',    ammo: 'a9',   L: .3,  H: .26, D: .045, buy: 420,  kit: 260,  lvl: 3, mounts: ['optic', 'muzzle', 'side', 'mag'] },
  // ---------- Maschinenpistolen ----------
  hornet:    { name: 'Hornet S9',     cls: 'smg',       ammo: 'a9',   L: .5,  H: .24, D: .05,  buy: 520,  kit: 320,  lvl: 2, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  stinger:   { name: 'Stinger V',     cls: 'smg',       ammo: 'a45',  L: .58, H: .26, D: .055, buy: 690,  kit: 430,  lvl: 3, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  ratchet:   { name: 'Ratchet R2',    cls: 'smg',       ammo: 'a9',   L: .55, H: .25, D: .055, buy: 610,  kit: 380,  lvl: 4, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  // ---------- Sturmgewehre ----------
  kestrel:   { name: 'Kestrel K7',    cls: 'rifle',     ammo: 'a762', L: .88, H: .27, D: .06,  buy: 640,  kit: 400,  lvl: 1, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  falcon:    { name: 'Falcon F4',     cls: 'rifle',     ammo: 'a556', L: .86, H: .26, D: .06,  buy: 760,  kit: 470,  lvl: 2, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  sabre:     { name: 'Sabre G8',      cls: 'rifle',     ammo: 'a762', L: .98, H: .27, D: .06,  buy: 880,  kit: 550,  lvl: 3, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  vanguard:  { name: 'Vanguard BP',   cls: 'rifle',     ammo: 'a556', L: .72, H: .28, D: .065, buy: 990,  kit: 620,  lvl: 4, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  // ---------- Schrotflinten ----------
  brute:     { name: 'Brute 12',      cls: 'shotgun',   ammo: 'a12',  L: .98, H: .2,  D: .06,  buy: 380,  kit: 240,  lvl: 1, mounts: ['optic', 'side'], nomag: true },
  coach:     { name: 'Coach DB',      cls: 'shotgun',   ammo: 'a12',  L: .95, H: .17, D: .07,  buy: 450,  kit: 280,  lvl: 2, mounts: [], nomag: true },
  riot:      { name: 'Riot S8',       cls: 'shotgun',   ammo: 'a12',  L: .96, H: .27, D: .065, buy: 820,  kit: 510,  lvl: 3, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  // ---------- Präzision ----------
  longshot:  { name: 'Longshot L24',  cls: 'precision', ammo: 'a762', L: 1.08, H: .22, D: .07, buy: 1150, kit: 720,  lvl: 3, mounts: ['optic', 'muzzle', 'under'] },
  marksman:  { name: 'Marksman DM',   cls: 'precision', ammo: 'a762', L: 1.04, H: .27, D: .065, buy: 1380, kit: 860, lvl: 4, mounts: ['optic', 'muzzle', 'under', 'side', 'mag'] },
  reaper:    { name: 'Reaper .50',    cls: 'precision', ammo: 'a50',  L: 1.1, H: .3,  D: .09,  buy: 3200, kit: 2000, lvl: 6, mounts: ['optic', 'muzzle'] },
  // ---------- Schwer ----------
  anvil:     { name: 'Anvil LMG',     cls: 'heavy',     ammo: 'a556', L: 1.05, H: .32, D: .1,  buy: 2400, kit: 1500, lvl: 5, mounts: ['optic', 'muzzle', 'side'] },
  thumper:   { name: 'Thumper GL',    cls: 'heavy',     ammo: 'a40',  L: .72, H: .26, D: .1,   buy: 1900, kit: 1200, lvl: 6, mounts: ['optic'], nomag: true },
};
export const WEAPON_IDS = Object.keys(WEAPONS);

// Mods: slot = Halterung an der Waffe (Marke m_<slot> im GLB), fits = Waffenklassen, fx = Wirkung im Spiel (laser/light/supp/comp, defense.js, events.js)
// Pistolen haben eigene, kleinere Aufsätze (…_p, Leon 03.12.2026): Lampe/Laser/Kombi für die Unterschiene (Slot side), Kompensator, Schalldämpfer,
// Magazinverlängerung. Die Gewehr-Varianten passen nicht mehr an Pistolen; alte Spielstände ziehen um (save.js migrate v6, PISTOL_MOD).
export const MODS = {
  rmr:       { name: 'Mini-Dot',       slot: 'optic',  fits: ['pistol'],                               buy: 110, lvl: 2 },
  reddot:    { name: 'Red Dot',        slot: 'optic',  fits: ['smg', 'rifle', 'shotgun', 'heavy'],      buy: 140, lvl: 1 },
  holo:      { name: 'Holo Sight',     slot: 'optic',  fits: ['smg', 'rifle', 'shotgun', 'heavy'],      buy: 190, lvl: 2 },
  scope4:    { name: '4× Scope',       slot: 'optic',  fits: ['rifle', 'precision', 'heavy'],           buy: 260, lvl: 2 },
  scope8:    { name: '8× Scope',       slot: 'optic',  fits: ['rifle', 'precision'],                    buy: 420, lvl: 3 },
  scope12:   { name: '12× Long Scope', slot: 'optic',  fits: ['precision'],                             buy: 640, lvl: 5 },
  supp_p:    { name: 'Pistol Suppressor', slot: 'muzzle', fits: ['pistol'],                             buy: 160, lvl: 2, fx: ['supp'] },
  supp_s:    { name: 'SMG Suppressor',    slot: 'muzzle', fits: ['smg'],                                buy: 160, lvl: 2, fx: ['supp'] },
  supp_r:    { name: 'Rifle Suppressor',  slot: 'muzzle', fits: ['rifle', 'precision', 'heavy'],        buy: 280, lvl: 3, fx: ['supp'] },
  comp_p:    { name: 'Pistol Compensator', slot: 'muzzle', fits: ['pistol'],                            buy: 90,  lvl: 1, fx: ['comp'] },
  comp:      { name: 'Compensator',    slot: 'muzzle', fits: ['smg', 'rifle', 'shotgun'],               buy: 90,  lvl: 1, fx: ['comp'] },
  brake:     { name: 'Muzzle Brake',   slot: 'muzzle', fits: ['rifle', 'precision', 'heavy'],           buy: 120, lvl: 2, fx: ['comp'] },
  vgrip:     { name: 'Vertical Grip',  slot: 'under',  fits: ['smg', 'rifle', 'shotgun'],               buy: 70,  lvl: 1 },
  agrip:     { name: 'Angled Grip',    slot: 'under',  fits: ['smg', 'rifle', 'shotgun'],               buy: 85,  lvl: 2 },
  bipod:     { name: 'Bipod',          slot: 'under',  fits: ['rifle', 'precision'],                    buy: 150, lvl: 2 },
  light_p:   { name: 'Pistol Light',   slot: 'side',   fits: ['pistol'],                               buy: 95,  lvl: 1, fx: ['light'] },
  laser_p:   { name: 'Pistol Laser',   slot: 'side',   fits: ['pistol'],                               buy: 120, lvl: 2, fx: ['laser'] },
  combo_p:   { name: 'Light/Laser Combo', slot: 'side', fits: ['pistol'],                              buy: 165, lvl: 3, fx: ['light', 'laser'] },
  laser:     { name: 'Laser Module',   slot: 'side',   fits: ['smg', 'rifle', 'shotgun', 'precision', 'heavy'], buy: 120, lvl: 2, fx: ['laser'] },
  light:     { name: 'Tac Light',      slot: 'side',   fits: ['smg', 'rifle', 'shotgun', 'precision', 'heavy'], buy: 95,  lvl: 1, fx: ['light'] },
  extmag_p:  { name: 'Extended Pistol Mag', slot: 'mag', fits: ['pistol'],                              buy: 75,  lvl: 2 },
  extmag:    { name: 'Extended Mag',   slot: 'mag',    fits: ['smg', 'rifle', 'shotgun', 'precision'],  buy: 75,  lvl: 2 },
  drum:      { name: 'Drum Mag',       slot: 'mag',    fits: ['smg', 'rifle', 'shotgun'],               buy: 210, lvl: 4 },
};
// Hat eine Aufsatz-Liste eine Wirkung? hasFx(['rmr', 'combo_p'], 'laser') → true
export const hasFx = (mods, fx) => (mods || []).some(m => MODS[m]?.fx?.includes(fx));
// Umzug alter Spielstände (v6): Gewehr-Aufsatz an einer Pistole → Pistolen-Variante, alter Pistolen-Schalldämpfer an einer MP → MP-Schalldämpfer
export const PISTOL_MOD = { laser: 'laser_p', light: 'light_p', comp: 'comp_p', extmag: 'extmag_p' };
export const SMG_MOD = { supp_p: 'supp_s' };
// Anzeige der Halterung (i18n-Schlüssel mslot.<…>): an Pistolen ist side die Zubehörschiene (unter dem Rahmen bzw. links an der Viper) → side_p.
// Für einen Aufsatz ohne Waffe zählt seine Klasse, wenn er nur an eine passt.
export const slotLabel = (slot, cls) => slot === 'side' && cls === 'pistol' ? 'side_p' : slot;
export const modSlotLabel = mid => slotLabel(MODS[mid]?.slot, MODS[mid]?.fits.length === 1 ? MODS[mid].fits[0] : null);
export const MOD_IDS = Object.keys(MODS);
export const SLOTS = ['optic', 'muzzle', 'under', 'side', 'mag'];

// Munition (eine Packung/Dose = ein Teil)
export const AMMO = {
  a9:   { name: '9 mm',     L: .13, H: .07, D: .09, hand: 1, buy: 24,  lvl: 1 },
  a45:  { name: '.45 ACP',  L: .13, H: .07, D: .09, hand: 1, buy: 28,  lvl: 1 },
  a357: { name: '.357',     L: .12, H: .07, D: .08, hand: 1, buy: 30,  lvl: 2 },
  a556: { name: '5.56 mm',  L: .28, H: .18, D: .12, hand: 2, buy: 62,  lvl: 2 },
  a762: { name: '7.62 mm',  L: .28, H: .18, D: .12, hand: 2, buy: 68,  lvl: 1 },
  a12:  { name: '12 Gauge', L: .15, H: .08, D: .1,  hand: 1, buy: 26,  lvl: 1 },
  a50:  { name: '.50 BMG',  L: .3,  H: .2,  D: .15, hand: 3, buy: 140, lvl: 6 },
  a40:  { name: '40 mm',    L: .34, H: .14, D: .22, hand: 3, buy: 180, lvl: 6 },
};
export const AMMO_IDS = Object.keys(AMMO);

// ---------- Verteidigung (Leon 02.12.2026: Einbrecher, echte Waffen aus dem Lager, Magazine selbst füllen, Westen, Putzen) ----------
// Magazine 'g:<fam>' je Waffenfamilie (cal = Patronen-Art, cap = Patronen). Neue Magazine kommen leer und werden an einer Munitionsschachtel gefüllt.
export const MAGS = {
  p9:   { name: 'P9 Mag 15',      cal: 'a9',   cap: 15,  buy: 28,  lvl: 1, L: .036, H: .135, D: .024, hand: 1 },
  p45:  { name: 'P45 Mag 10',     cal: 'a45',  cap: 10,  buy: 30,  lvl: 1, L: .036, H: .13,  D: .022, hand: 1 },
  s9:   { name: 'SMG Mag 30',     cal: 'a9',   cap: 30,  buy: 38,  lvl: 2, L: .04,  H: .23,  D: .025, hand: 1 },
  s45:  { name: 'SMG Mag 25 .45', cal: 'a45',  cap: 25,  buy: 40,  lvl: 3, L: .042, H: .22,  D: .027, hand: 1 },
  r556: { name: 'STANAG 30',      cal: 'a556', cap: 30,  buy: 36,  lvl: 2, L: .07,  H: .19,  D: .026, hand: 1 },
  r762: { name: 'Banana Mag 30',  cal: 'a762', cap: 30,  buy: 42,  lvl: 1, L: .085, H: .21,  D: .03,  hand: 1 },
  d762: { name: 'DMR Mag 10',     cal: 'a762', cap: 10,  buy: 48,  lvl: 3, L: .06,  H: .11,  D: .03,  hand: 1 },
  x50:  { name: '.50 Mag 5',      cal: 'a50',  cap: 5,   buy: 90,  lvl: 6, L: .08,  H: .12,  D: .036, hand: 1 },
  sg12: { name: 'Shotgun Box Mag 8', cal: 'a12', cap: 8, buy: 55,  lvl: 3, L: .08,  H: .17,  D: .04,  hand: 1 },
  b556: { name: 'Belt Box 100',   cal: 'a556', cap: 100, buy: 140, lvl: 5, L: .16,  H: .12,  D: .09,  hand: 2 },
};
export const MAG_IDS = Object.keys(MAGS);
// welche Magazinfamilie eine Waffe nimmt; Waffen ohne Wechselmagazin (Trommel, Röhre, Kipplauf) laden einzeln aus der Schachtel (TUBE = Plätze)
export const MAG_OF = { vexp9: 'p9', viper: 'p9', duke45: 'p45', hornet: 's9', ratchet: 's9', stinger: 's45', falcon: 'r556', vanguard: 'r556', kestrel: 'r762', sabre: 'r762',
  marksman: 'd762', longshot: 'd762', reaper: 'x50', riot: 'sg12', anvil: 'b556' };
export const TUBE = { hammer357: 6, brute: 6, coach: 2, thumper: 4 };
// Patronen je Munitionsschachtel (leere Schachtel verschwindet)
export const AMMO_BOX = { a9: 50, a45: 50, a357: 50, a556: 120, a762: 100, a12: 25, a50: 20, a40: 6 };
// Schusswerte je Klasse: dmg je Treffer (Schrot: je Kugel × pellets), rof = s zwischen Schüssen, auto = Dauerfeuer, spread = Streuung (rad, aus der Hüfte),
// recoil = Rückstoß (Blick), reload = Nachladen s (Röhre/Trommel: je Patrone), loud = Lärm (Dämpfer × 0,35)
export const GUN = {
  pistol:    { dmg: 24, rof: .17, auto: false, spread: .03,  recoil: .55, reload: 1.4, loud: 1 },
  smg:       { dmg: 17, rof: .075, auto: true, spread: .05,  recoil: .3,  reload: 1.9, loud: .9 },
  rifle:     { dmg: 30, rof: .1,  auto: true,  spread: .025, recoil: .5,  reload: 2.2, loud: 1.2 },
  shotgun:   { dmg: 11, rof: .8,  auto: false, spread: .085, recoil: 1.2, reload: .5,  loud: 1.3, pellets: 8 },
  precision: { dmg: 85, rof: .95, auto: false, spread: .006, recoil: 1.5, reload: 2.6, loud: 1.5 },
  heavy:     { dmg: 26, rof: .085, auto: true, spread: .06,  recoil: .45, reload: 4.2, loud: 1.4 },
};
export const GUN_OVR = { hammer357: { dmg: 45, rof: .4, reload: .45 }, marksman: { rof: .3 }, coach: { rof: .25, reload: .6 }, viper: { auto: true, rof: .07 },
  thumper: { dmg: 95, rof: 1, spread: .02, reload: .8, splash: 3, pellets: 1 }, reaper: { dmg: 140, rof: 1.3 } };
export const gunOf = wid => { const W = WEAPONS[wid]; if (!W) return null; return { ...GUN[W.cls], ...(GUN_OVR[wid] || {}), cls: W.cls, ammo: W.ammo, mag: MAG_OF[wid] || null, tube: TUBE[wid] || 0 }; };
// Kugelsichere Westen 'v:<stufe>': ap = Panzerungspunkte, absorb = Anteil des Schadens, den die Weste nimmt, slow = Gehtempo angezogen
export const VESTS = {
  light:  { name: 'Soft Vest IIIA',     ap: 50,  absorb: .7, buy: 650,  lvl: 1, hand: 2, slow: 1,   L: .46, H: .09, D: .36 },
  medium: { name: 'Plate Carrier III',  ap: 100, absorb: .8, buy: 1400, lvl: 3, hand: 3, slow: .97, L: .48, H: .12, D: .38 },
  heavy:  { name: 'Heavy Plates IV',    ap: 150, absorb: .9, buy: 2600, lvl: 5, hand: 4, slow: .92, L: .5,  H: .15, D: .4 },
};
export const VEST_IDS = Object.keys(VESTS);
// Putzzeug 'c:<id>' (Blut aufwischen): Wischmopp und Eimer; 1 × je Art von Anfang an in der Putzecke
export const CLEAN = {
  mop:    { name: 'Mop',    buy: 35, lvl: 1, hand: 2, L: 1.32, H: .06, D: .3 },
  bucket: { name: 'Bucket', buy: 25, lvl: 1, hand: 2, L: .36, H: .34, D: .36 },
};
export const CLEAN_IDS = Object.keys(CLEAN);
// Einbruch: frühestens nach minTime s Spielzeit und ab Stufe minLvl, nachts (hours von–bis), Chance je Nacht p = base + Lagerwert/valueDiv + Stufe × lvlP (max maxP),
// verstärkte Tore × gates. Alarm: warn s Vorwarnung (sonst noise s). n Einbrecher (von–bis), LP hp, fliehen unter flee, treffen mit acc (8 m, sinkt mit Abstand)
export const BURGLARY = {
  minTime: 900, minLvl: 2, from: 21.5, to: 4, base: .25, valueDiv: 90000, lvlP: .04, maxP: .7, gates: .5,
  warnAlarm: 25, warnNoise: 5, n: [2, 4], hp: 100, flee: .3, dmg: [7, 12], acc: .42, rof: [1, 1.6], sight: 16, carry: 4,
  safeCut: .12, safeCap: 4000, lootCap: 8000, insRefund: .7, insSelf: 300, koLoot: .12,
  heatBody: 2.5, raidBody: 2500, raidStain: 250, dumpCap: 6, stainRep: .5,
};
export const PLAYER_HP = { hp: 100, regenDelay: 6, regen: 4 };
export const HAND_W = { pistol: 1, smg: 2, rifle: 3, shotgun: 3, precision: 4, heavy: 5 };
export const KIT = { L: .58, H: .104, D: .36 };        // Teilesatz-Tablett (eine Waffe in Teilen, Schaumeinlage + Deckel; Leon 02.12.2026)
export const KIT_LONG = { L: .86, H: .104, D: .42 };   // langes Tablett (Gewehre, Flinten, Präzision, schwer)
export const trayOf = wid => (WEAPONS[wid]?.L || 0) > .62 ? 'tray_long' : 'tray';   // welches Tablett eine Waffe braucht
// Leergut: leere Tabletts ('e:tray' / 'e:tray_long') gehen an den Lieferanten zurück (Leergut-Rückgabe) und bringen Pfand
export const EMPTIES = { tray: { L: .58, H: .104, D: .36, deposit: 15 }, tray_long: { L: .86, H: .104, D: .42, deposit: 25 } };
export const EMPTY_IDS = Object.keys(EMPTIES);

// ---------- Labor-Waren (LABOR.md; alles erfunden, Herstellung rein abstrakt) ----------
// i: Zutat (beim „Schattenlieferanten“ bestellbar), b: Zwischenprodukt, d: Ware (Standard / Prime = Goldetikett).
// L/H/D in m wie bei Munition (liegend: fx = L, fz = D, fh = H), hand = Platz in der Hand, buy = Einkaufspreis (i:) bzw.
// Herstellkosten je Stück (b:/d:, nur für Wertrechnung), sell = Grundverkaufspreis je Stück (d:), lvl = ab Stufe.
export const INGREDIENTS = {
  seeds:  { name: 'Haze Seedlings',     L: .3,  H: .12, D: .2,  hand: 1, buy: 90,  lvl: 4 },   // Schachtel
  fert:   { name: 'Nutrient Mix',       L: .2,  H: .3,  D: .14, hand: 2, buy: 60,  lvl: 4 },   // Kanister
  reag_a: { name: 'Reagent Azure',      L: .26, H: .34, D: .18, hand: 2, buy: 220, lvl: 5 },   // Kanister blau
  reag_b: { name: 'Reagent Cobalt',     L: .26, H: .34, D: .18, hand: 2, buy: 190, lvl: 5 },   // Kanister grau
  cat:    { name: 'Catalyst Capsules',  L: .12, H: .14, D: .12, hand: 1, buy: 150, lvl: 5 },   // Dose
  base:   { name: 'Press Base',         L: .45, H: .14, D: .3,  hand: 3, buy: 120, lvl: 5 },   // Sack weiß
  dye:    { name: 'Dye "Flamingo"',     L: .08, H: .22, D: .08, hand: 1, buy: 70,  lvl: 5 },   // Flasche
  bags:   { name: 'Packaging',          L: .3,  H: .15, D: .2,  hand: 1, buy: 40,  lvl: 4 },   // Karton mit Tütchen/Döschen
  // Labor 2.0 (Leon 02.12.2026): Extraktor, Pilzkammer, Mischstation – alles erfunden
  solv:   { name: 'Solvent "Mist"',     L: .22, H: .32, D: .16, hand: 2, buy: 110, lvl: 5, need: 'z_lab2' },   // Kanister grün durchscheinend (Extraktor)
  spores: { name: 'Spore Kit "Mycel"',  L: .28, H: .1,  D: .2,  hand: 1, buy: 100, lvl: 5, need: 'z_lab2' },   // Schachtel mit Petrischalen (Pilzkammer)
  substr: { name: 'Grow Substrate',     L: .42, H: .16, D: .28, hand: 2, buy: 50,  lvl: 5, need: 'z_lab2' },   // Sack braun (Pilzkammer)
  syrup:  { name: 'Base Syrup "Neon"',  L: .2,  H: .3,  D: .14, hand: 2, buy: 90,  lvl: 5, need: 'z_lab2' },   // Kanister (Mischstation)
  flav:   { name: 'Flavor "Citrus Kick"', L: .08, H: .22, D: .08, hand: 1, buy: 60, lvl: 5, need: 'z_lab2' },  // Flasche (Mischstation)
  filler: { name: 'Filler "Chalk"',     L: .4,  H: .14, D: .26, hand: 2, buy: 30,  lvl: 5, need: 'z_lab2' },   // Sack grau (Mischstation: Strecken)
};
export const INGREDIENT_IDS = Object.keys(INGREDIENTS);
// Zwischenprodukte: Station, die sie liefert (LAB_RECIPES), Ware, die daraus wird
export const BATCHES = {
  haze:  { name: 'Haze Harvest',   L: .45, H: .12, D: .2,  hand: 2, lvl: 4, ware: 'haze' },   // Bündel getrocknet
  ice:   { name: 'Blue Ice Tray',  L: .4,  H: .05, D: .3,  hand: 2, lvl: 5, ware: 'ice' },    // Kristallblech
  pills: { name: 'Pink Panther Tray', L: .32, H: .06, D: .24, hand: 1, lvl: 5, ware: 'pills' }, // Pillenschale
  wax:   { name: 'Amber Wax Slab',  L: .3,  H: .04, D: .22, hand: 1, lvl: 5, ware: 'wax', need: 'z_lab2' },    // Bernstein-Platte auf Backpapier (Extraktor)
  caps:  { name: 'Violet Cap Crate', L: .36, H: .1, D: .26, hand: 2, lvl: 5, ware: 'caps', need: 'z_lab2' },   // Steige mit getrockneten Pilzen (Pilzkammer)
  drops: { name: 'Neon Drops Jug',  L: .2,  H: .26, D: .2,  hand: 2, lvl: 5, ware: 'drops', need: 'z_lab2' },  // Kanne mit leuchtender Flüssigkeit (Mischstation)
};
export const BATCH_IDS = Object.keys(BATCHES);
// Ware (Prime-Varianten = <id>_p)
// Ware = durchsichtige Päckchen 16 × 10 cm (labgoods.glb lab_d_*), je Sorte eigene Form: Haze praller Beutel, Ice Vakuum-Ziegel mit Klebeband, Pills Zipbeutel mit Kopfkarte
export const WARES = {
  haze:    { name: 'Green Haze',        L: .16, H: .05, D: .1,  hand: 1, sell: 270, lvl: 4, from: 'haze' },
  haze_p:  { name: 'Green Haze Prime',  L: .16, H: .05, D: .1,  hand: 1, sell: 405, lvl: 4, from: 'haze', prime: true },
  ice:     { name: 'Blue Ice',          L: .16, H: .04, D: .1,  hand: 1, sell: 690, lvl: 5, from: 'ice' },
  ice_p:   { name: 'Blue Ice Prime',    L: .16, H: .04, D: .1,  hand: 1, sell: 1035, lvl: 5, from: 'ice', prime: true },
  pills:   { name: 'Pink Panther',      L: .16, H: .03, D: .1,  hand: 1, sell: 345, lvl: 5, from: 'pills' },
  pills_p: { name: 'Pink Panther Prime', L: .16, H: .03, D: .1,  hand: 1, sell: 515, lvl: 5, from: 'pills', prime: true },
  wax:     { name: 'Amber Wax',         L: .1,  H: .05, D: .1,  hand: 1, sell: 860, lvl: 5, from: 'wax', need: 'z_lab2' },     // Glasdöschen mit Bernstein
  wax_p:   { name: 'Amber Wax Prime',   L: .1,  H: .05, D: .1,  hand: 1, sell: 1290, lvl: 5, from: 'wax', prime: true, need: 'z_lab2' },
  caps:    { name: 'Violet Cap',        L: .14, H: .06, D: .1,  hand: 1, sell: 390, lvl: 5, from: 'caps', need: 'z_lab2' },    // Pappschachtel mit Sichtfenster
  caps_p:  { name: 'Violet Cap Prime',  L: .14, H: .06, D: .1,  hand: 1, sell: 585, lvl: 5, from: 'caps', prime: true, need: 'z_lab2' },
  drops:   { name: 'Neon Drops',        L: .12, H: .09, D: .06, hand: 1, sell: 470, lvl: 5, from: 'drops', need: 'z_lab2' },   // 3 Tropffläschchen auf Karte
  drops_p: { name: 'Neon Drops Prime',  L: .12, H: .09, D: .06, hand: 1, sell: 705, lvl: 5, from: 'drops', prime: true, need: 'z_lab2' },
};
export const WARE_IDS = Object.keys(WARES);
export const LAB_YIELD = 5;          // 1 Zwischenprodukt + 1 Verpackung → 5 Einheiten Ware
export const PRIME_Q = .8;           // Prime ab Minispiel-Qualität 80 %
// Helfer-Geräte (Labor 2.0): Analysegerät senkt die Prime-Grenze, Vakuumierer packt schneller und mehr, Klimagerät, Bewässerung
export const LAB_HELP = { primeQ: .72, vacuumHold: .5, vacuumYield: 1, climateTime: .75, climateQ: .08, sprinklerHit: .5, chemistQ: .62 };
// Rezepte je Station: in = verbrauchte Teile {Schlüssel: Anzahl}, out = Ergebnis, dur = s (Wachsen/Trocknen/Minispiel)
//   growbox: Setzlinge + Nährlösung → wächst dur s (4 Stufen, 4 Pflanzen) → Ernte (1 Bündel je Pflanze = yield) ans Trockengestell (via), dort dur s → yield × b:haze
//   packtable: beliebiges Zwischenprodukt (in 'b:*') + Verpackung → LAB_YIELD × Ware (Prime nach Qualität des Zwischenprodukts)
export const LAB_RECIPES = {
  growbox:   { in: { 'i:seeds': 1, 'i:fert': 1 }, out: 'b:haze', via: 'dryrack', dur: 240, stages: 4, plants: 4, yield: 4 },
  dryrack:   { in: {}, from: 'growbox', out: 'b:haze', dur: 60, yield: 4 },
  reactor:   { in: { 'i:reag_a': 1, 'i:reag_b': 1, 'i:cat': 1 }, out: 'b:ice', dur: 30 },
  press:     { in: { 'i:base': 1, 'i:dye': 1 }, out: 'b:pills', dur: 20 },
  packtable: { in: { 'b:*': 1, 'i:bags': 1 }, out: 'd:*', yield: LAB_YIELD, dur: 8 },
  // Labor 2.0 (Laborerweiterung z_lab2): Extraktor (Minispiel Temperatur), Pilzkammer (wächst wie die Growbox, Pflege = Nebel), Mischstation
  extractor: { in: { 'b:haze': 2, 'i:solv': 1 }, out: 'b:wax', dur: 25 },
  shroom:    { in: { 'i:spores': 1, 'i:substr': 1 }, out: 'b:caps', dur: 200, stages: 4, plants: 6, yield: 3 },
  // Mischstation: zwei Rezepte – Neon Drops (Minispiel Rühren) oder Strecken (beliebiges Zwischenprodukt + Füllstoff → 2 Stück, Qualität × cutQ)
  mixer:     { in: { 'i:syrup': 1, 'i:flav': 1, 'i:dye': 1 }, out: 'b:drops', dur: 20,
               alt: { cut: { in: { 'b:*': 1, 'i:filler': 1 }, out: 'b:*', yield: 2, dur: 6 } } },
};
export const CUT_Q = .7;             // Strecken: Qualität × 0,7 (Prime geht verloren, Menge verdoppelt)
export const LAB_STATIONS = Object.keys(LAB_RECIPES);
// Herstellkosten eines Zwischenprodukts (Zutaten) bzw. einer Einheit Ware (+ Verpackung, geteilt durch Ausbeute)
const batchCost = id => { const st = LAB_STATIONS.find(s => LAB_RECIPES[s].out === 'b:' + id && Object.keys(LAB_RECIPES[s].in).length), r = LAB_RECIPES[st]; return Math.round(Object.entries(r.in).reduce((s, [k, n]) => s + (k.startsWith('b:') ? batchCost(k.slice(2)) : INGREDIENTS[k.slice(2)].buy) * n, 0) / (r.yield || 1)); };
const wareCost = id => Math.round((batchCost(WARES[id].from) + INGREDIENTS.bags.buy) / LAB_YIELD);
export const isDrug = key => typeof key === 'string' && (key.startsWith('d:') || key.startsWith('b:'));

// ---------- Ware: einheitliche Beschreibung jeder Art (Waffe, Bausatz, Mod, Munition, Zutat, Zwischenprodukt, Labor-Ware) ----------
// key: 'w:falcon' (Waffe), 'k:falcon' (Bausatz), 'm:reddot' (Mod), 'a:a556' (Munition), 'i:seeds' (Zutat), 'b:ice' (Zwischenprodukt), 'd:ice_p' (Ware)
// buyable = im Großhandel bestellbar (alles außer b:/d:)
// ---------- Waffen-Einzelteile (Leon 01.12.2026: Bausätze kommen als lose Teile aus dem Schacht, nicht im Karton) ----------
// Schlüssel 'p:<wid>.<teil>' (z. B. 'p:vexp9.barrel'); die Teile einer Waffe stammen aus deren Modell (assets.js setWeaponParts),
// ohne Modell (Regeltests) eine Standardliste je Klasse. Alle Teile einer Waffe zählen als eine Art (eine Hand, ein Fach-Etikett 'p:<wid>').
export const PART_ORDER = ['receiver', 'barrel', 'handguard', 'stock', 'grip', 'sight', 'mag', 'extra'];
const PART_DIM = { receiver: [.45, .6, 1], barrel: [.42, .2, .5], handguard: [.3, .4, 1], stock: [.32, .65, .9], grip: [.14, .7, .8], sight: [.18, .3, .6], mag: [.1, .75, .6], extra: [.2, .35, .8] };
const _wparts = {};
export const setWeaponParts = (wid, list) => { if (list?.length) _wparts[wid] = [...list].sort((a, b) => PART_ORDER.indexOf(a) - PART_ORDER.indexOf(b)); };
export const partsOf = wid => _wparts[wid] || (WEAPONS[wid]?.cls === 'pistol' ? ['receiver', 'barrel', 'grip', 'mag'] : ['receiver', 'barrel', 'handguard', 'stock', 'grip', 'mag']);
export const partKey = (wid, part) => `p:${wid}.${part}`;
export const partOf = key => { if (!key?.startsWith('p:')) return null; const [wid, part] = key.slice(2).split('.'); return { wid, part }; };
// Gruppe für Hand und Regal-Etikett: alle Teile einer Waffe = 'p:<wid>', sonst der Schlüssel selbst
export const groupKey = key => key?.startsWith('p:') ? 'p:' + key.slice(2).split('.')[0] : key;
// aus einer Menge Ware vollständige Teilesätze bilden: [{ wid, items:[je Teil eines] }]
export function partSets(items) {
  const by = new Map();
  for (const it of items) { const p = partOf(it.key); if (!p || it.mods?.length) continue; const m = by.get(p.wid) || by.set(p.wid, new Map()).get(p.wid); (m.get(p.part) || m.set(p.part, []).get(p.part)).push(it); }
  const out = [];
  for (const [wid, m] of by) {
    const need = partsOf(wid), n = Math.min(...need.map(pt => m.get(pt)?.length || 0));
    for (let i = 0; i < n; i++) out.push({ wid, items: need.map(pt => m.get(pt)[i]) });
  }
  return out;
}

export function kindOf(key) {
  const [t, id] = key.split(':');
  if (t === 'p') {   // Waffen-Einzelteil
    const [wid, part] = id.split('.'), w = WEAPONS[wid], f = PART_DIM[part] || PART_DIM.extra, n = partsOf(wid).length;
    return { t, id, wid, part, name: w.name, L: Math.max(.06, w.L * f[0]), H: Math.max(.03, w.H * f[1]), D: Math.max(.02, w.D * f[2]), rest: 'flat', hand: (HAND_W[w.cls] + 1) / n,   // ein ganzer Satz belegt so viel Platz in der Hand wie früher der Karton
      buy: Math.round(w.kit / n), lvl: w.lvl, cls: w.cls, buyable: false };
  }
  if (t === 'w') { const w = WEAPONS[id]; return { t, id, name: w.name, L: w.L, H: w.H, D: w.D, rest: 'side', hand: HAND_W[w.cls], buy: w.buy, lvl: w.lvl, cls: w.cls, buyable: true }; }
  if (t === 'k') { const w = WEAPONS[id], T = trayOf(id) === 'tray_long' ? KIT_LONG : KIT; return { t, id, name: w.name, L: T.L, H: T.H, D: T.D, rest: 'flat', hand: HAND_W[w.cls] + 1, buy: w.kit, lvl: w.lvl, cls: w.cls, buyable: true, tray: trayOf(id) }; }
  if (t === 'e') { const x = EMPTIES[id]; return { t, id, name: id, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: 1, buy: 0, deposit: x.deposit, lvl: 1, buyable: false }; }
  if (t === 'm') { const m = MODS[id]; return { t, id, name: m.name, L: .16, H: .08, D: .06, rest: 'flat', hand: 1, buy: m.buy, lvl: m.lvl, slot: m.slot, buyable: true }; }
  if (t === 'g') { const x = MAGS[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: x.lvl, buyable: true, cal: x.cal, cap: x.cap }; }
  if (t === 'v') { const x = VESTS[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: x.lvl, buyable: true, ap: x.ap }; }
  if (t === 'c') { const x = CLEAN[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: x.lvl, buyable: true }; }
  if (t === 'a') { const a = AMMO[id]; return { t, id, name: a.name, L: a.L, H: a.H, D: a.D, rest: 'flat', hand: a.hand, buy: a.buy, lvl: a.lvl, buyable: true }; }
  if (t === 'i') { const x = INGREDIENTS[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: x.lvl, buyable: true, lab: true, need: x.need }; }
  if (t === 'b') { const x = BATCHES[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: batchCost(id), lvl: x.lvl, buyable: false, lab: true, ware: x.ware, need: x.need }; }
  if (t === 'x' || t === 't') { const x = EV_GOODS[t + ':' + id]; if (!x) throw new Error('unknown kind ' + key); return { t, id, name: id, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, sell: x.sell, lvl: 1, buyable: false, ev: true }; }   // Ereignis-Ware (ev_*.js)
  if (t === 'f') { const x = CONSUME[id]; if (!x) throw new Error('unknown kind ' + key); return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: 1, buyable: false, food: true, buff: x.buff }; }
  if (t === 'r') { const x = REFILL[id]; if (!x) throw new Error('unknown kind ' + key); return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: x.buy, lvl: x.lvl, buyable: true, need: x.need, fill: x.fill, at: x.at }; }
  if (t === 'd') { const x = WARES[id]; return { t, id, name: x.name, L: x.L, H: x.H, D: x.D, rest: 'flat', hand: x.hand, buy: wareCost(id), sell: x.sell, lvl: x.lvl, buyable: false, lab: true, prime: !!x.prime, from: x.from, need: x.need }; }
  throw new Error('unknown kind ' + key);
}
// ---------- Konsumgüter (Leon 04.12.2026, consume.js; Modelle consume.glb food_<id> / refill_<id>) ----------
// f:<id> = eine Portion zum Verzehren (F in der Hand) · buy = Preis am Automaten bzw. beim Lieferdienst (0 = frei: Kaffee, Wasser, Erste Hilfe)
// buff = Wirkung (BUFFS) · from = Station (Marke/Spot der Halle) · need = Ausbau, ohne den es die Station nicht gibt
export const CONSUME = {
  cigs:   { name: 'Cigarette',      L: .088, H: .022, D: .055, hand: .25, buy: 12, buff: 'cig',    from: 'vend_cig',   need: 'breakroom' },
  coffee: { name: 'Coffee',         L: .12,  H: .09,  D: .084, hand: .5,  buy: 0,  buff: 'coffee', from: 'coffee' },
  water:  { name: 'Water',          L: .072, H: .092, D: .07,  hand: .5,  buy: 0,  buff: 'water',  from: 'water' },
  energy: { name: 'VOLT Energy',    L: .065, H: .166, D: .068, hand: .5,  buy: 6,  buff: 'energy', from: 'vend_drink', need: 'breakroom' },
  choco:  { name: 'Moose Bar',      L: .16,  H: .023, D: .054, hand: .25, buy: 4,  buff: 'snack',  from: 'vend_snack', need: 'breakroom' },
  chips:  { name: 'Chips',          L: .18,  H: .05,  D: .13,  hand: .5,  buy: 5,  buff: 'snack',  from: 'vend_snack', need: 'breakroom' },
  pizza:  { name: "Nonna's Pizza",  L: .34,  H: .047, D: .34,  hand: 1,   buy: 38, buff: 'food',   from: 'delivery' },
  doner:  { name: 'Döner',          L: .2,   H: .065, D: .074, hand: .5,  buy: 14, buff: 'food',   from: 'delivery' },
  shake:  { name: 'Protein Shake',  L: .066, H: .2,   D: .069, hand: .5,  buy: 0,  buff: 'shake',  from: 'fridge',     need: 'breakroom', stock: 12 },
  gum:    { name: 'Frost Gum',      L: .078, H: .018, D: .023, hand: .25, buy: 0,  buff: 'gum',    from: 'gum',        need: 'shop',      stock: 12 },
  cigar:  { name: 'Reserva Cigar',  L: .155, H: .021, D: .022, hand: .25, buy: 0,  buff: 'cigar',  from: 'humidor',    need: 'humidor',   stock: 10 },
  whisky: { name: 'Old Forge 12',   L: .08,  H: .085, D: .078, hand: .5,  buy: 0,  buff: 'whisky', from: 'whisky',     stock: 12 },
  medkit: { name: 'First Aid Kit',  L: .204, H: .067, D: .124, hand: 1,   buy: 0,  buff: 'medkit', from: 'firstaid',   stock: 4 },
  pills:  { name: 'Painkillers',    L: .051, H: .085, D: .049, hand: .25, buy: 0,  buff: 'pills',  from: 'firstaid',   stock: 4 },
};
export const CONSUME_IDS = Object.keys(CONSUME);
// r:<id> = Nachfüllset (Laptop-Bestellung, kommt mit der Lieferung; Lagerist oder Spieler bringt es zur Station, E füllt auf)
// fill = was es auffüllt ({ Ware: Stück }), need = Ausbau
export const REFILL = {
  firstaid: { name: 'First Aid Refill',  L: .4,  H: .2,   D: .28, hand: 2,   buy: 90,  lvl: 1, fill: { medkit: 4, pills: 4 }, at: 'firstaid' },
  shake:    { name: 'Protein Shake Pack', L: .21, H: .205, D: .14, hand: 1.5, buy: 60,  lvl: 2, fill: { shake: 12 }, at: 'fridge', need: 'breakroom' },
  cigar:    { name: 'Reserva Cigar Box', L: .26, H: .063, D: .18, hand: 1,   buy: 240, lvl: 4, fill: { cigar: 10 }, at: 'humidor', need: 'humidor' },
  whisky:   { name: 'Old Forge 12 (Bottle)', L: .11, H: .32, D: .11, hand: 1, buy: 120, lvl: 1, fill: { whisky: 12 }, at: 'whisky' },
  gum:      { name: 'Frost Gum Carton',  L: .26, H: .1,   D: .16, hand: 1,   buy: 30,  lvl: 3, fill: { gum: 12 }, at: 'gum', need: 'shop' },
};
export const REFILL_IDS = Object.keys(REFILL);
// Wirkungen (Sekunden echte Spielzeit; 1 Spielstunde ≈ 50 s). Gleiche Wirkung erneut = Dauer verlängern (bis max), nie stärker.
//   fx: Faktoren/Zuschläge, die andere Module abfragen (consume.fx(name)): speed/run (Laufen), spread/reload (Zielen/Nachladen),
//   work (Werkbank, Packen), regen (Leben je s), dmg (erlittener Schaden), hand/bundle (Tragen), shop/vip/buyer (Preise), steer (Stapler)
//   instant: sofort (hp = Leben) · side: Nachteil (eigene Wirkung, startet am Ende bzw. bei Überdosis) · clears: hebt diese Wirkungen auf
export const BUFFS = {
  cig:    { dur: 150, max: 300, fx: { spread: .7, reload: 1.25 }, cough: true },
  coffee: { dur: 180, max: 360, fx: { work: 1.25 } },
  jitter: { dur: 60,  max: 120, fx: { spread: 1.4 }, bad: true, shake: .6 },
  energy: { dur: 120, max: 240, fx: { run: 1.25, speed: 1.1 }, side: 'crash' },
  crash:  { dur: 40,  max: 40,  fx: { run: .8, speed: .8 }, bad: true },
  snack:  { dur: 120, max: 240, fx: { regen: 1.5 }, instant: { hp: 15 } },
  food:   { dur: 240, max: 480, fx: { hand: 4 }, side0: 'full' },
  full:   { dur: 30,  max: 30,  fx: { run: .85, speed: .85 }, bad: true },
  shake:  { dur: 240, max: 480, fx: { bundle: 1, hand: 2 } },
  gum:    { dur: 180, max: 360, fx: { shop: 1.1 } },
  cigar:  { dur: 240, max: 480, fx: { vip: 1.15, buyer: 1.15 } },
  whisky: { dur: 150, max: 300, fx: { dmg: .7, steer: .6 }, sway: 1 },
  medkit: { dur: 0, instant: { hp: 60 } },
  pills:  { dur: 120, max: 240, fx: { regenX: 2, regenDelay: 2 } },
  water:  { dur: 0, clears: ['jitter', 'whisky_sway', 'cough', 'crash'] },
  sober:   { dur: 0, fx: {}, hidden: true },    // intern (consume.js): Wasser nach Whisky → kein Schwanken bis zum Ende der Whisky-Wirkung
  nocough: { dur: 0, fx: {}, hidden: true },    // intern: Wasser nach Zigarette → kein Husten
};
export const COFFEE_JITTER = { n: 3, win: 240 };     // 3. Tasse innerhalb von 4 Minuten → Zittern
export const PIZZA_SLICES = 8;                       // eine Pizza = 8 Stück (jedes Stück verlängert die Wirkung, die erste startet sie)
export const DELIVERY = { eta: 45, fee: 5 };          // Lieferdienst: Ankunft nach ~45 s, Liefergebühr
// Dart (Scheibe p_dartboard in der Pausenecke): Ringe in m (Standardmaße), Reihenfolge im Uhrzeigersinn ab oben
export const DART = { order: [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5], bull: .00635, obull: .0159, tri0: .099, tri1: .107, dbl0: .162, dbl1: .17, board: .2255, oche: 2.37, start: 501 };
// Treffer (x rechts, y oben, Meter vom Mittelpunkt, Blick auf die Scheibe) → { n: Punkte, mul: 1|2|3, seg, ring: 'bull'|'obull'|'single'|'triple'|'double'|'out'|'miss' }
export function dartScore(x, y) {
  const r = Math.hypot(x, y), D = DART;
  if (r > D.board) return { n: 0, mul: 0, seg: 0, ring: 'miss' };
  if (r <= D.bull) return { n: 50, mul: 2, seg: 25, ring: 'bull' };
  if (r <= D.obull) return { n: 25, mul: 1, seg: 25, ring: 'obull' };
  let a = Math.atan2(x, y) * 180 / Math.PI; a = (a + 360 + 9) % 360;   // 0° = oben, im Uhrzeigersinn; Sektor 20 = −9°…9°
  const seg = D.order[Math.floor(a / 18) % 20];
  if (r > D.dbl1) return { n: 0, mul: 0, seg, ring: 'out' };
  const mul = r >= D.dbl0 ? 2 : (r >= D.tri0 && r <= D.tri1) ? 3 : 1;
  return { n: seg * mul, mul, seg, ring: mul === 2 ? 'double' : mul === 3 ? 'triple' : 'single' };
}
// 501 Double-Out: Wurf anrechnen → { left, bust, win }
export function dart501(left, hit) {
  const rest = left - hit.n;
  if (rest < 0 || rest === 1 || (rest === 0 && hit.mul !== 2)) return { left, bust: true, win: false };
  return { left: rest, bust: false, win: rest === 0 };
}

// Ereignis-Ware (Hallen-Ereignisse, ev_truck.js/ev_hall.js): x = Fehllieferung (Gummihuhn, im Laden als Gag verkäuflich), t = Werkzeug (Auffangeimer fürs Dachleck)
export const EV_GOODS = {
  'x:rubberchicken': { L: .42, H: .1, D: .13, hand: .5, buy: 6, sell: 15 },
  't:bucket': { L: .31, H: .29, D: .31, hand: 1, buy: 0, sell: 12 },
};
export const ALL_KEYS = [...WEAPON_IDS.map(i => 'w:' + i), ...WEAPON_IDS.map(i => 'k:' + i), ...MOD_IDS.map(i => 'm:' + i), ...AMMO_IDS.map(i => 'a:' + i), ...EMPTY_IDS.map(i => 'e:' + i),
  ...MAG_IDS.map(i => 'g:' + i), ...VEST_IDS.map(i => 'v:' + i), ...CLEAN_IDS.map(i => 'c:' + i),
  ...INGREDIENT_IDS.map(i => 'i:' + i), ...BATCH_IDS.map(i => 'b:' + i), ...WARE_IDS.map(i => 'd:' + i), ...Object.keys(EV_GOODS),
  ...CONSUME_IDS.map(i => 'f:' + i), ...REFILL_IDS.map(i => 'r:' + i)];
export const fitsMod = (wid, mid) => { const w = WEAPONS[wid], m = MODS[mid]; return !!w && !!m && m.fits.includes(w.cls) && w.mounts.includes(m.slot); };

// Abgelegte Maße: fx (längs), fz (Tiefe), fh (Höhe) nach dem Hinlegen
export function footprint(key) {
  const k = kindOf(key);
  return k.rest === 'side' ? { fx: k.L, fz: k.H, fh: k.D } : { fx: k.L, fz: k.D, fh: k.H };
}
// Wert für Auftragspreise: Waffe = Kaufpreis × 1,3 + Mods × 1,4; Munition × 1,35; Labor-Ware = Grundverkaufspreis
export function valueOf(key, mods = []) {
  const k = kindOf(key), base = k.t === 'd' || k.ev ? k.sell : Math.round(k.buy * (k.t === 'w' ? 1.3 : 1.35));
  return base + mods.reduce((s, m) => s + Math.round(MODS[m].buy * 1.4), 0);
}

// ---------- Welt ----------
export const HOME = { x: 47, y: 52 };
export const REGIONS = {
  ironhall: { x: 56, y: 44, dist: 35, bonus: 0 },
  portesk:  { x: 30, y: 58, dist: 50, bonus: .05 },
  nordmark: { x: 50, y: 18, dist: 70, bonus: .1 },
  sandmeer: { x: 70, y: 70, dist: 85, bonus: .12 },
  pass:     { x: 76, y: 30, dist: 95, bonus: .15 },
  south:    { x: 40, y: 84, dist: 110, bonus: .18 },
  islands:  { x: 14, y: 30, dist: 130, bonus: .25 },
};
export const REGION_IDS = Object.keys(REGIONS);

// Kunden: bevorzugte Klassen, Mod-Wünsche, Regionen, Preisfaktor, ab Stufe
export const CLIENTS = {
  blackridge: { classes: ['pistol', 'rifle', 'smg'],          modChance: .5, regions: ['ironhall', 'nordmark'], pay: 1.0,  lvl: 1 },
  oldpines:   { classes: ['shotgun', 'precision', 'rifle'],   modChance: .4, regions: ['nordmark', 'pass'],     pay: .95,  lvl: 1 },
  starfall:   { classes: ['pistol', 'rifle', 'smg', 'shotgun', 'heavy'], modChance: .7, regions: ['portesk', 'south'], pay: 1.15, lvl: 1 },
  harbor:     { classes: ['rifle', 'shotgun', 'pistol'],      modChance: .3, regions: ['portesk', 'islands'],   pay: 1.0,  lvl: 2 },
  rangers:    { classes: ['rifle', 'precision', 'smg'],       modChance: .6, regions: ['sandmeer', 'south'],    pay: 1.1,  lvl: 2 },
  vance:      { classes: ['precision', 'pistol', 'rifle'],    modChance: .8, regions: ['islands', 'portesk'],   pay: 1.3,  lvl: 3 },
  museum:     { classes: ['pistol', 'shotgun', 'rifle', 'precision'], modChance: .1, regions: ['ironhall', 'pass'], pay: 1.25, lvl: 3 },
  border:     { classes: ['rifle', 'smg', 'heavy', 'precision'], modChance: .6, regions: ['nordmark', 'pass', 'sandmeer'], pay: 1.05, lvl: 4 },
  // Labor-Kunden (erst mit z_lab): drugs = Anteil Aufträge mit Labor-Ware, guns = Chance auf zusätzliche Waffen-Zeilen
  velvet:     { classes: ['pistol'],                          modChance: .3, regions: ['ironhall', 'portesk'],  pay: 1.05, lvl: 5, need: 'z_lab', drugs: 1, guns: .25 },   // Nachtclub Velvet
  ironsaints: { classes: ['pistol', 'smg', 'shotgun'],        modChance: .4, regions: ['pass', 'sandmeer', 'nordmark'], pay: 1.1, lvl: 5, need: 'z_lab', drugs: 1, guns: .6 },   // Biker-Club Iron Saints
};
export const CLIENT_IDS = Object.keys(CLIENTS);

export const LEVELS = [0, 150, 450, 1000, 1900, 3300, 5300, 8000, 12000, 17500];

// Ausbauten (Plan: crate/AUSBAU.md). cat = Reiter im Laptop: hall | carry | tools | auto | fleet.
// need: id oder Liste von ids (alle nötig). Orte im Lager: Marken spot_<id> / zone_<id>_<n> in hall.glb.
const hr = n => ({ cat: 'hall', cost: 2500, lvl: 5, need: n === 1 ? 'hall2' : ['hall2', 'hrack' + (n - 1)] });
export const UPGRADES = {
  // ---------- Halle ----------
  z_racks:    { cat: 'hall',  cost: 1500,  lvl: 1 },
  rack3:      { cat: 'hall',  cost: 700,   lvl: 1, need: 'z_racks' },
  pnet:       { cat: 'hall',  cost: 2400,  lvl: 2 },   // Taubenschutz-Netz vor den Rolltoren (ev_hall.js: keine Tauben mehr)
  rack4:      { cat: 'hall',  cost: 1100,  lvl: 2, need: ['z_racks', 'rack3'] },
  rack5:      { cat: 'hall',  cost: 1600,  lvl: 3, need: ['z_racks', 'rack4'] },
  rack6:      { cat: 'hall',  cost: 2200,  lvl: 4, need: ['z_racks', 'rack5'] },
  z_workshop: { cat: 'hall',  cost: 3000,  lvl: 2 },
  bench2:     { cat: 'hall',  cost: 1500,  lvl: 2, need: 'z_workshop' },
  z_dock2:    { cat: 'hall',  cost: 5000,  lvl: 2 },
  pack2:      { cat: 'hall',  cost: 1200,  lvl: 2, need: 'z_dock2' },
  z_dock3:    { cat: 'hall',  cost: 8000,  lvl: 4, need: 'z_dock2' },
  pack3:      { cat: 'hall',  cost: 2600,  lvl: 4, need: ['z_dock3', 'pack2'] },
  z_showroom: { cat: 'hall',  cost: 4000,  lvl: 2 },
  wall2:      { cat: 'hall',  cost: 900,   lvl: 2, need: 'z_showroom' },
  neon:       { cat: 'hall',  cost: 2500,  lvl: 2, need: 'z_showroom' },
  z_range:    { cat: 'hall',  cost: 3500,  lvl: 3 },
  range:      { cat: 'hall',  cost: 2000,  lvl: 3, need: 'z_range' },
  hall2:      { cat: 'hall',  cost: 40000, lvl: 5, need: 'z_racks' },
  hrack1: hr(1), hrack2: hr(2), hrack3: hr(3), hrack4: hr(4), hrack5: hr(5), hrack6: hr(6), hrack7: hr(7), hrack8: hr(8),
  cratestore: { cat: 'hall',  cost: 12000, lvl: 6, need: 'hall2' },
  breakroom:  { cat: 'hall',  cost: 2500,  lvl: 2 },   // Pausenecke (consume.js): Zigaretten-, Getränke-, Snackautomat und Protein-Kühlschrank
  humidor:    { cat: 'hall',  cost: 3000,  lvl: 4 },   // Humidor im Geheimraum: Zigarren (VIP/Großabnehmer zahlen mehr)   // Kistenlager Halle 2 (Vorschlag A, ersetzt die Galerie): 17 Bodenplätze für Holzkisten
  // ---------- Tragen & Transport ----------
  carry1:     { cat: 'carry', cost: 400,   lvl: 1 },
  carry2:     { cat: 'carry', cost: 1500,  lvl: 2, need: 'carry1' },
  carry3:     { cat: 'carry', cost: 4000,  lvl: 3, need: 'carry2' },
  cart:       { cat: 'carry', cost: 1200,  lvl: 2 },
  jack:       { cat: 'carry', cost: 4500,  lvl: 3 },
  forklift:   { cat: 'carry', cost: 15000, lvl: 5, need: 'jack' },
  // ---------- Werkzeuge ----------
  express:    { cat: 'tools', cost: 1000,  lvl: 2 },
  driver:     { cat: 'tools', cost: 1400,  lvl: 2 },
  air:        { cat: 'tools', cost: 3500,  lvl: 3, need: 'driver' },
  modjig:     { cat: 'tools', cost: 2500,  lvl: 3 },
  directpack: { cat: 'tools', cost: 4500,  lvl: 3 },   // fertige Waffe für einen Auftrag gleich in dessen offene Kiste (logistics.js)
  // ---------- Automaten + Software ----------
  belt:       { cat: 'auto',  cost: 9000,  lvl: 4, need: 'z_racks' },
  sorter:     { cat: 'auto',  cost: 14000, lvl: 5, need: 'belt' },
  assembler:  { cat: 'auto',  cost: 18000, lvl: 5, need: 'z_workshop' },
  modbot:     { cat: 'auto',  cost: 22000, lvl: 6, need: 'assembler' },
  packbot:    { cat: 'auto',  cost: 25000, lvl: 6, need: 'sorter' },
  loader:     { cat: 'auto',  cost: 16000, lvl: 6, need: 'z_dock2' },
  sw_dispatch:{ cat: 'auto',  cost: 4000,  lvl: 3 },
  sw_reorder: { cat: 'auto',  cost: 6000,  lvl: 4 },
  sw_accept:  { cat: 'auto',  cost: 8000,  lvl: 5 },
  // ---------- Flotte ----------
  truck2:     { cat: 'fleet', cost: 6000,  lvl: 3, need: 'z_dock2' },
  truck3:     { cat: 'fleet', cost: 9500,  lvl: 5, need: ['z_dock3', 'truck2'] },
  bigtruck:   { cat: 'fleet', cost: 3800,  lvl: 3 },
  heavytruck: { cat: 'fleet', cost: 12000, lvl: 6, need: 'bigtruck' },
  turbo:      { cat: 'fleet', cost: 7000,  lvl: 4 },
  armor:      { cat: 'fleet', cost: 9000,  lvl: 5 },
  insurance:  { cat: 'fleet', cost: 2000,  lvl: 3 },
  // ---------- Labor (LABOR.md Abschnitt 2; Spots spot_<id> in lab.glb) ----------
  z_lab:      { cat: 'lab',   cost: 20000, lvl: 5, need: 'hall2' },   // Anbau an der Westseite von Halle 2 (Geheimtür in deren Westwand)
  growbox1:   { cat: 'lab',   cost: 3000,  lvl: 5, need: 'z_lab' },
  growbox2:   { cat: 'lab',   cost: 3000,  lvl: 5, need: ['z_lab', 'growbox1'] },
  dryrack:    { cat: 'lab',   cost: 1500,  lvl: 5, need: 'z_lab' },
  packtable:  { cat: 'lab',   cost: 2000,  lvl: 5, need: 'z_lab' },
  stash:      { cat: 'lab',   cost: 6000,  lvl: 5, need: 'z_lab' },
  reactor:    { cat: 'lab',   cost: 12000, lvl: 5, need: 'z_lab' },
  press:      { cat: 'lab',   cost: 8000,  lvl: 5, need: 'z_lab' },
  // Labor 2.0 (Leon 02.12.2026): Erweiterung nach Westen (durch die alte Hintertür), neue Geräte dort, Helfer-Geräte im alten Raum
  z_lab2:     { cat: 'lab',   cost: 18000, lvl: 5, need: 'z_lab' },
  extractor:  { cat: 'lab',   cost: 14000, lvl: 5, need: ['z_lab2', 'dryrack'] },
  shroom:     { cat: 'lab',   cost: 9000,  lvl: 5, need: 'z_lab2' },
  mixer:      { cat: 'lab',   cost: 10000, lvl: 5, need: 'z_lab2' },
  sprinkler:  { cat: 'lab',   cost: 4500,  lvl: 5, need: 'growbox1' },          // Bewässerung: verpasste Pflege zählt halb (Growbox, Pilzkammer)
  vacuum:     { cat: 'lab',   cost: 3500,  lvl: 5, need: 'packtable' },         // Vakuumierer: schneller abpacken, +1 Päckchen
  analyzer:   { cat: 'lab',   cost: 6500,  lvl: 5, need: 'z_lab' },             // Analysegerät: Prime schon ab 72 %, Qualität überall sichtbar
  climate:    { cat: 'lab',   cost: 5500,  lvl: 5, need: 'z_lab' },             // Klimagerät: Wachsen/Trocknen 25 % schneller, +8 % Qualität beim Wachsen
  lawyer:     { cat: 'lab',   cost: 8000,  lvl: 5 },
  // ---------- Hinterhofladen (LABOR.md Abschnitt 3; shop.glb) ----------
  shop:       { cat: 'shop',  cost: 15000, lvl: 3 },
  shop_neon:  { cat: 'shop',  cost: 1200,  lvl: 3, need: 'shop' },
  shop_case:  { cat: 'shop',  cost: 3500,  lvl: 4, need: 'shop' },
  shop_cam:   { cat: 'shop',  cost: 2500,  lvl: 4, need: 'shop' },
  shop_uv:    { cat: 'shop',  cost: 1800,  lvl: 3, need: 'shop' },          // Geldprüfgerät: prüft Scheine an der Kasse selbst (Blüten, events.js / EVENTS.md)
  // ---------- Sicherheit (Einbrüche, defense) ----------
  alarm:      { cat: 'sec',   cost: 1800,  lvl: 2 },                     // Alarmanlage: früh gewarnt (Sirene), Personal versteckt sich sofort
  cams:       { cat: 'sec',   cost: 3500,  lvl: 3, need: 'alarm' },      // Kameras: Einbrecher auf dem Laptop/der Kamerakarte
  gates:      { cat: 'sec',   cost: 6000,  lvl: 3 },                     // verstärkte Tore: halb so viele Einbrüche, Aufbrechen dauert länger
  burg_ins:   { cat: 'sec',   cost: 2500,  lvl: 2 },                     // Einbruchversicherung: 70 % der Beute erstattet (300 $ Selbstbehalt)
  guardhouse: { cat: 'sec',   cost: 15000, lvl: 4 },                     // Wachhaus am Hoftor (empire.js): Voraussetzung für den Sicherheitsdienst
  // ---------- Luxus (Grundstück Süd, empire.js / EMPIRE.md) ----------
  lot_south:  { cat: 'lux',   cost: 60000, lvl: 4 },                     // Grundstück Süd: Gasse hinter den Hallen, Tor vom Hof, Pflaster, Zaun
  garage3:    { cat: 'lux',   cost: 45000, lvl: 5, need: 'lot_south' },  // Garage mit 3 Stellplätzen (Autos kaufen: Reiter Imperium)
  lounge:     { cat: 'lux',   cost: 120000, lvl: 6, need: 'lot_south' }, // Chef-Lounge: Bar, Billard, Spielautomat, Sofa/TV, Trophäenwand
};
export const UPGRADE_IDS = Object.keys(UPGRADES);
export const UPGRADE_CATS = ['hall', 'carry', 'tools', 'auto', 'fleet', 'lab', 'shop', 'sec', 'lux'];
export const ZONES = ['z_racks', 'z_workshop', 'z_dock2', 'z_dock3', 'z_showroom', 'z_range', 'hall2'];
export const needsOf = id => { const n = UPGRADES[id]?.need; return n ? (Array.isArray(n) ? n : [n]) : []; };

// Personal (je Rolle bis max Personen); hire = Einstellen, wage = Lohn je Spielminute
export const STAFF = {
  stocker: { hire: 2000, wage: 30, lvl: 3, need: null, max: 1 },
  fitter:  { hire: 3000, wage: 45, lvl: 4, need: null, max: 1 },
  packer:  { hire: 4000, wage: 50, lvl: 5, need: null, max: 1 },
  trucker: { hire: 3000, wage: 35, lvl: 5, need: null, max: 1 },
  clerk:   { hire: 3500, wage: 40, lvl: 4, need: 'shop', max: 1 },   // Verkäufer im Hinterhofladen (füllt die Ladenfächer selbst nach)
  chemist: { hire: 5000, wage: 55, lvl: 5, need: 'z_lab', max: 1 },  // Laborant: erntet, bedient Stationen (ohne Prime), packt ab, räumt Ware ins Laborregal
};
export const STAFF_IDS = Object.keys(STAFF);

// Ereignis je Lkw-Fahrt (Summe p = 1); delay verlängert die Hinfahrt in s
export const TRUCK_EVENTS = [
  { kind: 'none',      p: .70, delay: 0 },
  { kind: 'customs',   p: .15, delay: 30 },
  { kind: 'breakdown', p: .10, delay: 45 },
  { kind: 'robbery',   p: .05, delay: 0 },
];
export const INSURE_PREMIUM = .04;      // je Fahrt vom Ladungswert
export const INSURE_REFUND = .8;        // Erstattung bei Überfall
export const TURBO_FACTOR = .75;        // Fahrzeit mit turbo
export const FAIL_XP = .25;             // Ruf-Abzug bei verlorener Ladung (Anteil der Auftrags-xp)
// Mengenrabatt je Ware im Großhandel (absteigend nach min)
export const BULK = [{ min: 50, off: .15 }, { min: 20, off: .08 }];

export const START_MONEY = 3500;
export const HAND_CAP = [6, 8, 12, 16];   // ohne / carry1 / carry2 / carry3
// Waffen-Bündel (Leon 02.12.2026): gleiche Waffen (gleiche Art, Mods egal) in einer Hand werden gebündelt getragen –
// die erste belegt HAND_W ihrer Klasse, jede weitere nur BUNDLE_W; je Hand höchstens BUNDLE_MAX (+ BUNDLE_UP je Trage-Ausbau carry1…3).
// Grundausstattung (6 Plätze): 8 Pistolen, 6 MPs, 5 Gewehre/Flinten, 3 Präzisionsgewehre, 1 schwere Waffe. Andere Ware zählt wie bisher je Stück.
export const BUNDLE_W = { pistol: .7, smg: .8, rifle: .75, shotgun: .75, precision: 1, heavy: 1.5 };
export const BUNDLE_MAX = { pistol: 8, smg: 6, rifle: 5, shotgun: 5, precision: 4, heavy: 3 };
export const BUNDLE_UP = { pistol: 2, smg: 1, rifle: 1, shotgun: 1, precision: 1, heavy: 1 };
export const bundleMax = (cls, lvl = 0) => (BUNDLE_MAX[cls] || 1) + (BUNDLE_UP[cls] || 0) * lvl;
// Platz, den eine Hand (Liste von Ware einer Art) belegt: Waffen derselben Art als Bündel, sonst Summe je Stück
export function handLoad(list) {
  if (!list?.length) return 0;
  const k0 = kindOf(list[0].key);
  if (k0.t === 'w' && list.every(it => it.key === list[0].key)) return k0.hand + (list.length - 1) * (BUNDLE_W[k0.cls] ?? k0.hand);
  return list.reduce((s, it) => s + kindOf(it.key).hand, 0);
}
export const DELIVERY_DELAY = [10, 4];
export const TRUCK_FUEL = 1.2;
export const OFFER_COUNT = 4;
export const OFFER_REFRESH = 25;
export const OFFER_LIFE = 300;
export const CRATE_IN = { w: 1.12, d: .62, h: .44 };
export const SAVE_VERSION = 6;   // 4: Regale 2 Fächer je Ebene · 5: Hallen-Umbau Vorschlag A, Galerie → Kistenlager · 6: eigene Pistolen-Aufsätze (save.js migrate)

// ---------- Tageszeit: voller 24-h-Tag (Leons Optik-Wunsch: echte Nächte mit Laternen/Sternen) ----------
// Ein Spieltag = period s Spielzeit; der helle Teil (dawn…dusk Uhr) nimmt dayFrac davon ein, die Nacht läuft schneller.
// Start bei start Uhr (Nachmittag wie bisher). Reine Funktion der Spielzeit S.time.
//   hourAt(t) → 0…24 · todAt(t) → 0 (6 Uhr) … 1 (20 Uhr), nachts 1 bzw. 0 (für Laden/Licht-Kurven) · dayAt(t) → laufender Tag (Wechsel um Mitternacht)
export const DAY = { period: 1200, dawn: 5.5, dusk: 20.5, dayFrac: .75, start: 14.7 };
const _dayH = DAY.dusk - DAY.dawn, _nightH = 24 - _dayH;
const _u0 = (DAY.start - DAY.dawn) / _dayH * DAY.dayFrac;       // Phase bei t = 0
const _phase = t => (t || 0) / DAY.period + _u0;
const _hourU = u => { u -= Math.floor(u); return u < DAY.dayFrac ? DAY.dawn + u / DAY.dayFrac * _dayH : (DAY.dusk + (u - DAY.dayFrac) / (1 - DAY.dayFrac) * _nightH) % 24; };
export const hourAt = t => _hourU(_phase(t));
export const todAt = t => { const h = hourAt(t); return h >= 6 && h <= 20 ? (h - 6) / 14 : h > 20 ? 1 : 0; };
// Phase von Mitternacht (u bei 0 Uhr) → Tageszähler wechselt um 0 Uhr
const _uMid = DAY.dayFrac + (24 - DAY.dusk) / _nightH * (1 - DAY.dayFrac);
export const dayAt = t => Math.floor(_phase(t) - _uMid + 1);
export const dayStartAt = t => (dayAt(t) - 1 + _uMid - _u0) * DAY.period;   // Spielzeit, zu der der laufende Tag (0 Uhr) begann

// ---------- Hinterhofladen ----------
// Kundschaft je Minute = base × Straßenruf × Uhrzeit × Leuchtschild × Sortiment × Preis × Qualität (siehe Economy.customerRate)
export const SHOP = {
  base: 1.9, rep0: 10, priceMin: .7, priceMax: 1.5, priceStep: .05,
  neon: 1.35, caseKinds: 2,                 // shop_case: zählt wie 2 Arten mehr im Sortiment (Vitrine)
  evening: [.6, 1.6], eveningH: [10, 17.5],  // Faktor morgens → abends, Übergang 10–17,5 Uhr; nachts bleibt es voll (bis 5 Uhr)
  repSale: .35, repMiss: 1, repRefuse: .5,  // Straßenruf je verkaufter Einheit / verpasstem / abgewiesenem Kunden
  patience: [35, 90], qty: [1, 3], drugWeight: 3,   // Labor-Ware wird 3× so oft verlangt wie eine Waffen-/Munitionsart
};
// ---------- Großabnehmer (Ankauf ganzer Holzkisten, woodcrate.js + Economy.buyer*) ----------
// Zahlt einen Anteil vom Einkaufspreis des Inhalts (Waffe: Kaufpreis fertig + Mods, Munition: Kaufpreis je Schachtel) – immer darunter.
// Tageskurs je Art zwischen rate[k][0] und [1] (aus Seed + Tag, wechselt um Mitternacht); volle Kiste + full. Geld bei Ankunft des Lkw,
// Hitze je Teil (halb so viel wie im Laden), kein Ruf/keine Erfahrung. Ort auf der Karte (x, y wie REGIONS), Fahrstrecke dist.
export const BUYER = { x: 64, y: 61, dist: 40, rate: { w: [.55, .75], a: [.5, .7] }, full: .1, heat: { w: .15, a: .02 } };
// ---------- Hitze / Razzia ----------
export const HEAT = {
  max: 100, warn: 70, warnReset: 60, raid: 90,
  decay: 1.1,                                // je Spielminute
  sell: { d: 1.2, w: .3, a: .04 },            // je verkaufter Einheit im Laden
  contract: .25,                             // je Einheit Labor-Ware in einem ausgelieferten Auftrag
  lab: { growbox: 1.2, dryrack: .2, reactor: 3.5, press: 2, packtable: .4, extractor: 3, shroom: 1, mixer: 1.5 },   // je Durchgang (noteLab)
  tick: 30, raidP: .25, raidPPer: .08,       // Streife alle 30 s ab 90: Chance .25 + .08 je Punkt über 90
  fine: .1, lawyer: .5, after: 35,           // Bußgeld 10 % des Geldes (Anwalt: halbiert), Hitze danach
  bribe: { base: 1500, pct: .01, drop: 30 }, // Bestechung: 1 500 $ + 1 % des Geldes → −30 Hitze
};
// ---------- Laufende Kosten ($ je Spielstunde = 3 600 s Spielzeit; gebucht alle COST_EVERY s) ----------
export const COST_EVERY = 300;
export const RENT = {
  z_racks: 1200, z_workshop: 1800, z_dock2: 3000, z_dock3: 4800, z_showroom: 2400, z_range: 2100, hall2: 30000, cratestore: 6000,
  z_lab: 6000, shop: 4000, z_lab2: 4500,
  lot_south: 2400, lounge: 3600,   // Grundstück Süd, Chef-Lounge (empire.js)
};
export const POWER = {
  garage3: 900, guardhouse: 450,   // Garage, Wachhaus (empire.js)
  belt: 3000, sorter: 4800, assembler: 6000, modbot: 6000, packbot: 7200, loader: 4800, neon: 600, range: 600,
  growbox1: 1800, growbox2: 1800, dryrack: 600, reactor: 6000, press: 3600, packtable: 300, shop_neon: 600, shop_cam: 300, shop_case: 300,
  extractor: 4200, shroom: 1500, mixer: 1800, sprinkler: 300, vacuum: 300, analyzer: 600, climate: 2400,
  alarm: 300, cams: 600,
};

// ---------- Gestaltung von Halle 1, Halle 2 und Labor (js/custom.js, Laptop-Reiter „Gestalten“; Leon 03.12.2026) ----------
// Bereiche wie die Spiegel-Räume in surface.js. Flächen: Platz → [RegExp auf den Teilstück-Namen der Vorlage, Materialnamen, Farbart].
// assets.js gibt diesen Teilstücken ein eigenes Material je Bereich (Hof, Nachbarhäuser und andere Modelle behalten ihre Farbe).
export const STYLE_AREAS = {
  hall:  { box: [[-16.3, -.05, -11.3], [16.3, 6.5, 11.3]], need: null },
  hall2: { box: [[-36.5, -.05, -11.3], [-15.9, 6.2, 11.3]], need: 'hall2' },
  lab:   { box: [[-48.3, -.05, -4.3], [-36.6, 3.2, 4.3]], need: 'z_lab' },
};
export const STYLE_SURF = {
  hall:  { wall: [/^hall_shell_/, ['tin_red'], 'paint'], brick: [/^hall_shell_/, ['brick'], 'brick'], beam: [/^hall_(shell|in|roof)_/, ['steel_blue'], 'metal'],
           floor: [/^hall_shell_/, ['concrete'], 'floor'], accent: [/^hall_(in|shell|roof)_/, ['hazard_y'], 'accent'] },
  hall2: { wall: [/^hall2_shell_/, ['tin_red'], 'paint'], brick: [/^hall2_shell_/, ['brick'], 'brick'], beam: [/^hall2_(shell|in|roof)_/, ['steel_blue'], 'metal'],
           floor: [/^hall2_shell_/, ['concrete'], 'floor'], accent: [/^hall2_(in|cs|shell)_/, ['hazard_y'], 'accent'] },
  lab:   { wall: [/^lab(wing|shell|gang)/, ['labr_foil', 'labr_block', 'labr_white'], 'paint'], panel: [/^lab(wing|shell|gang)/, ['labr_ply', 'labr_batten'], 'wood'],
           floor: [/^lab(shell|wing|ext|gang)/, ['concrete_d', 'labr_floor', 'labr_floor2', 'labr_floor_d'], 'floor'] },   // sichtbarer Laborboden ist concrete_d
};
// Farben je Art: id → [Farbe, Rauheit|null, Metall|null, Preis, Ruf-Stufe]; 'orig' = wie gebaut (immer frei). Einmal gekauft gilt eine Farbe in allen Bereichen.
// Licht: Farbton der weißen Hallenlampen (bunte Lampen wie Grow-Licht bleiben).
export const STYLE_KINDS = {
  paint:  { orig: [null, null, null, 0, 1], graphite: ['#3b3f44', null, null, 1800, 1], grey: ['#8d9297', null, null, 1800, 1], white: ['#d6d3cb', null, null, 2200, 2],
            petrol: ['#1f5661', null, null, 2600, 2], olive: ['#59623a', null, null, 2600, 2], navy: ['#24385a', null, null, 2600, 3], mustard: ['#b8892a', null, null, 3000, 3],
            bordeaux: ['#5c1f26', null, null, 3000, 4], black: ['#1d1e20', null, null, 3400, 5] },
  brick:  { orig: [null, null, null, 0, 1], dark: ['#4a2a22', null, null, 1200, 1], white: ['#cfc8bb', .75, null, 1600, 2], grey: ['#6f6c68', null, null, 1600, 2], black: ['#2a2726', null, null, 2200, 4] },
  metal:  { orig: [null, null, null, 0, 1], black: ['#1e2024', null, null, 900, 1], yellow: ['#d9a521', null, null, 1200, 2], red: ['#9c2b25', null, null, 1200, 2],
            white: ['#d6d4ce', null, null, 1200, 2], green: ['#2f5a3c', null, null, 1500, 3], orange: ['#c8641e', null, null, 1500, 3] },
  floor:  { orig: [null, null, null, 0, 1], epoxy_grey: ['#7d8288', .34, null, 3500, 2], epoxy_green: ['#4f6b55', .34, null, 3800, 2], epoxy_blue: ['#3f5c78', .34, null, 3800, 3],
            polished: ['#a29f97', .22, null, 4500, 3], dark: ['#3a3c3e', .45, null, 4200, 4], red: ['#7a3a30', .38, null, 4500, 4], sand: ['#c2ae86', .6, null, 3200, 2] },
  accent: { orig: [null, null, null, 0, 1], orange: ['#e0701c', null, null, 800, 1], red: ['#c4302a', null, null, 800, 2], green: ['#3fa34d', null, null, 900, 2],
            blue: ['#2f7fd0', null, null, 900, 3], pink: ['#e04f9a', null, null, 1200, 4], white: ['#e8e6df', null, null, 700, 1] },
  wood:   { orig: [null, null, null, 0, 1], dark: ['#6b4a2e', null, null, 900, 1], white: ['#d8d2c4', .7, null, 1100, 2], black: ['#26221f', null, null, 1400, 3], green: ['#3f5a45', null, null, 1400, 3] },
  light:  { orig: [null, null, null, 0, 1], neutral: ['#fff2de', null, null, 700, 1], cool: ['#dde9ff', null, null, 900, 2], amber: ['#ffb45e', null, null, 900, 2],
            rose: ['#ffb3cf', null, null, 1500, 4], mint: ['#c6ffe0', null, null, 1500, 4] },
};
// Firmenname & Logo (Stufe 2): Schilder einmal kaufen (Wandleuchtkasten in Halle 1, Firmenschild an der Hofeinfahrt, Aufkleber auf den Lkw-Türen),
// danach Name, Zeichen, Farben und Schrift jederzeit gratis ändern. Plätze: Mitte des Kastens (wall: Fläche nach −z, facade: nach +x),
// pylon = Fuß des Mastes (Flächen nach ±x: Straße und Hof).
export const BRAND = {
  cost: 4000, lvl: 2, maxLen: 22,
  syms: ['none', 'crosshair', 'bullet', 'shield', 'crown', 'bolt', 'star', 'diamond', 'gear'],
  cols: ['#f2efe6', '#e7b21e', '#e0701c', '#c4302a', '#3fa34d', '#2f7fd0', '#7a4ac8', '#1d1e20', '#3b3f44', '#1f5661', '#5c1f26', '#c9a24a'],
  fonts: ['stencil', 'block'],
  wall: { p: [-5.33, 4.28, 10.86], w: 3.2, h: .8 },          // Platz der Leuchtreklame (spot_neon); mit Ausbau „neon“ ersetzt das Schild sie in Neon-Optik
  facade: { p: [16.53, 6.9, 0], w: 7.0, h: .8 },              // Ostgiebel über dem Tor, deckt den alten Neon-Schriftzug ab
  pylon: { p: [39.6, 0, 3.0], w: 2.0, h: 1.1, top: 3.6 },      // Mast im Hof zwischen Lkw-Spur 1 und 2 (je ≥ 0,5 m frei), weg vom Laufweg z ≈ 9 und der Lieferwagen-Spur z ≈ −4
};
// Deko zum Aufstellen (Stufe 3, Modelle blender/b_hdecor.py → assets/hdecor.glb, Vorlage hd_<id>): kind floor (Boden) / wall (Wand).
// Preis, Ruf-Stufe; Verkauf bringt DECOR_SELL vom Preis zurück. Höchstens DECOR_MAX Stücke insgesamt.
export const DECOR = {
  plant: { kind: 'floor', cost: 450, lvl: 1 }, rug: { kind: 'floor', cost: 700, lvl: 1 }, poster: { kind: 'wall', cost: 250, lvl: 1 },
  clock: { kind: 'wall', cost: 350, lvl: 1 }, table: { kind: 'floor', cost: 600, lvl: 2 }, sofa: { kind: 'floor', cost: 1800, lvl: 2 },
  bag: { kind: 'floor', cost: 1500, lvl: 2 }, dart: { kind: 'wall', cost: 900, lvl: 2 }, banner: { kind: 'wall', cost: 1200, lvl: 2 },
  coffee: { kind: 'floor', cost: 2400, lvl: 3 }, vending: { kind: 'floor', cost: 3200, lvl: 3 }, neon: { kind: 'wall', cost: 2000, lvl: 3 },
  arcade: { kind: 'floor', cost: 4500, lvl: 4 }, trophy: { kind: 'floor', cost: 3800, lvl: 4 },
};
export const DECOR_MAX = 40, DECOR_SELL = .5;
export const BRAND0 = () => ({ on: false, name: '', sym: 'crosshair', c1: '#f2efe6', c2: '#e7b21e', bg: '#1d1e20', font: 'stencil' });
export const STYLE0 = () => ({ own: {}, sel: { hall: {}, hall2: {}, lab: {} }, brand: BRAND0(), decor: [], nid: 1 });

// ---------- Imperium, Luxus, Macht & Schutz (empire.js, EMPIRE.md – Leon 04.12.2026: „irgendwas muss man sich mit dem Geld kaufen können“) ----------
// Geschäfte auf der Stadtkarte: Preis, Ruf-Stufe, Einnahmen $ je Spieltag (20 min), Vorteil (perk: Name → Faktor, economy._pk), Lage auf der Karte (x 0–160, y 0–100)
export const EMP_DAY = 1200;   // Spieltag in s (DAY.period)
export const EMP_PROPS = {
  kiosk:    { cost: 8000,    lvl: 2,  inc: 900,   perk: null,                        map: [104, 62], dist: 'dock' },
  laundry:  { cost: 22000,   lvl: 3,  inc: 2000,  perk: { heatDecay: 1.35 },         map: [118, 40], dist: 'old' },
  garage:   { cost: 35000,   lvl: 3,  inc: 2600,  perk: { trip: .88 },               map: [86, 30],  dist: 'ind' },
  bar:      { cost: 55000,   lvl: 4,  inc: 4200,  perk: { customers: 1.2 },          map: [128, 58], dist: 'old' },
  club:     { cost: 70000,   lvl: 5,  inc: 4800,  perk: { contract: 1.06 },          map: [72, 48],  dist: 'ind' },
  depot:    { cost: 95000,   lvl: 5,  inc: 5200,  perk: { buy: .92 },                map: [52, 66],  dist: 'dock' },
  nightclub:{ cost: 160000,  lvl: 6,  inc: 11000, perk: { xp: 1.12 },                map: [140, 24], dist: 'center' },
  freight:  { cost: 240000,  lvl: 7,  inc: 14000, perk: { buyer: 1.1 },              map: [40, 40],  dist: 'dock' },
  casino:   { cost: 420000,  lvl: 8,  inc: 26000, perk: null,                        map: [112, 16], dist: 'center' },
  terminal: { cost: 800000,  lvl: 9,  inc: 42000, perk: { delivery: .7, buyer: 1.1 },map: [26, 74],  dist: 'dock' },
};
export const EMP_PROP_IDS = Object.keys(EMP_PROPS);
// Ausbau je Geschäft (Stufe 1–3): Kosten = Anteil des Kaufpreises, Einnahmen +40 % je Stufe · Schutz (Wachleute vor Ort) 0–3: Kosten, Angriffs-Erfolg der Rivalen
export const EMP_UP = { cost: [.5, 1, 2], inc: .4, max: 3 };
export const EMP_PROT = { cost: [.12, .25, .45], lose: [.7, .4, .18, .05], max: 3 };
// Rivalen (Don Waschbär): Angriff auf ein Geschäft alle 25–45 Spielminuten (ab dem 2. Geschäft oder Stufe 4), 120 s Vorwarnung.
// Abwehr: Schutzgeld (15 % des Preises, sicher) oder Wachtrupp schicken (2 500 $ + 3 % des Preises, halbiert die Verlustchance) · sonst Wurf gegen EMP_PROT.lose
// Verloren → Geschäft beschädigt (keine Einnahmen, kein Vorteil) bis zur Reparatur (25 % des Preises). Gewonnen → Ruf +XP
export const EMP_RIVAL = { every: [1500, 2700], warn: 120, minProps: 2, minLvl: 4, pay: .15, squad: [2500, .03], squadF: .5, repair: .25, xp: 60 };
// Kontakte (Macht): Abo je Spieltag, wird zu Tagesbeginn abgebucht (fehlt Geld → Kontakt springt ab)
export const EMP_CONTACTS = {
  harbor: { day: 2500, lvl: 3, perk: { delivery: .6 } },                  // Hafenmeister: Bestellungen 40 % schneller
  police: { day: 4500, lvl: 4, perk: { heatGain: .7, raidP: .4 } },       // Polizeichef: weniger Hitze, Razzien seltener
  judge:  { day: 3500, lvl: 5, perk: { fine: .2 } },                      // Richter: Bußgeld bei Razzien −80 %
  mayor:  { day: 6500, lvl: 6, perk: { rent: .6 } },                      // Bürgermeister: Miete und Strom −40 %
};
export const EMP_CONTACT_IDS = Object.keys(EMP_CONTACTS);
// Schutz der Halle: Sicherheitsdienst (Wachleute nachts im Hof/an den Toren, schießen auf Einbrecher), Lohn je Spieltag
export const EMP_GUARDS = { hire: 6000, day: 1800, max: 3, lvl: 4, burgP: [1, .7, .45, .25], dmg: [14, 22], rof: [1.1, 1.8], acc: .55 };
// Luxus (Grundstück Süd hinter den Hallen): Ausbau-Ids in UPGRADES (cat 'lux'); Autos und Sammlerwaffen hier
export const LUX_CARS = {
  coupe:  { cost: 85000,  lvl: 5, vmax: 22, acc: 7.5, name: 'Vantage GT' },
  muscle: { cost: 110000, lvl: 6, vmax: 24, acc: 8.5, name: 'Bulldog 770' },
  suv:    { cost: 140000, lvl: 6, vmax: 19, acc: 6,   name: 'Atlas Prestige' },
  hyper:  { cost: 450000, lvl: 9, vmax: 32, acc: 12,  name: 'Stiletto X' },
};
export const LUX_CAR_IDS = Object.keys(LUX_CARS);
// vergoldete Sammlerwaffen für die Trophäenwand der Lounge (Modell der Waffe, Goldmaterial), Preis, Stufe
export const LUX_TROPHIES = { kestrel: { cost: 25000, lvl: 5 }, vexp9: { cost: 18000, lvl: 5 }, brute: { cost: 30000, lvl: 6 }, reaper: { cost: 60000, lvl: 7 }, longshot: { cost: 90000, lvl: 8 }, anvil: { cost: 150000, lvl: 9 } };
export const LUX_TROPHY_IDS = Object.keys(LUX_TROPHIES);
// Spielautomat in der Lounge: Einsatz, Gewinntabelle (3 gleiche → × mult; 2 Kirschen → × 2)
export const SLOT = { bets: [100, 1000, 10000], reels: ['cherry', 'bell', 'bar', 'seven', 'gun', 'gold'], weights: [30, 22, 18, 10, 14, 6], pay3: { cherry: 5, bell: 8, bar: 12, seven: 40, gun: 20, gold: 100 }, pay2cherry: 2 };
