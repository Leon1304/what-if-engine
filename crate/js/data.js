// Crate & Caliber – Spieldaten (rein, ohne Three.js; läuft auch in Node für die Tests).
// Alle Namen sind erfunden. Die ids sind zugleich die Objektnamen in den GLBs (w_<id>, mod_<id>, ammo_<id>, siehe crate/ASSETS.md).
// L = Länge in m (für Ablage/Kisten), hand = Platz in der Hand, buy = Preis komplett, kit = Preis Bausatz (Montage an der Werkbank).

export const CLASSES = ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy'];

export const WEAPONS = {
  // ---------- Pistolen ----------
  vexp9:     { name: 'Vex P9',        cls: 'pistol',    ammo: 'a9',   L: .19, H: .14, D: .035, buy: 190,  kit: 120,  lvl: 1, mounts: ['optic', 'muzzle', 'side'] },
  duke45:    { name: 'Duke 45',       cls: 'pistol',    ammo: 'a45',  L: .22, H: .14, D: .035, buy: 240,  kit: 150,  lvl: 1, mounts: ['muzzle', 'side'] },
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

// Mods: slot = Halterung an der Waffe (Marke m_<slot> im GLB), fits = Waffenklassen
export const MODS = {
  rmr:       { name: 'Mini-Dot',       slot: 'optic',  fits: ['pistol'],                               buy: 110, lvl: 2 },
  reddot:    { name: 'Red Dot',        slot: 'optic',  fits: ['smg', 'rifle', 'shotgun', 'heavy'],      buy: 140, lvl: 1 },
  holo:      { name: 'Holo Sight',     slot: 'optic',  fits: ['smg', 'rifle', 'shotgun', 'heavy'],      buy: 190, lvl: 2 },
  scope4:    { name: '4× Scope',       slot: 'optic',  fits: ['rifle', 'precision', 'heavy'],           buy: 260, lvl: 2 },
  scope8:    { name: '8× Scope',       slot: 'optic',  fits: ['rifle', 'precision'],                    buy: 420, lvl: 3 },
  scope12:   { name: '12× Long Scope', slot: 'optic',  fits: ['precision'],                             buy: 640, lvl: 5 },
  supp_p:    { name: 'Pistol Suppressor', slot: 'muzzle', fits: ['pistol', 'smg'],                      buy: 160, lvl: 2 },
  supp_r:    { name: 'Rifle Suppressor',  slot: 'muzzle', fits: ['rifle', 'precision', 'heavy'],        buy: 280, lvl: 3 },
  comp:      { name: 'Compensator',    slot: 'muzzle', fits: ['pistol', 'smg', 'rifle', 'shotgun'],     buy: 90,  lvl: 1 },
  brake:     { name: 'Muzzle Brake',   slot: 'muzzle', fits: ['rifle', 'precision', 'heavy'],           buy: 120, lvl: 2 },
  vgrip:     { name: 'Vertical Grip',  slot: 'under',  fits: ['smg', 'rifle', 'shotgun'],               buy: 70,  lvl: 1 },
  agrip:     { name: 'Angled Grip',    slot: 'under',  fits: ['smg', 'rifle', 'shotgun'],               buy: 85,  lvl: 2 },
  bipod:     { name: 'Bipod',          slot: 'under',  fits: ['rifle', 'precision'],                    buy: 150, lvl: 2 },
  laser:     { name: 'Laser Module',   slot: 'side',   fits: ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy'], buy: 120, lvl: 2 },
  light:     { name: 'Tac Light',      slot: 'side',   fits: ['pistol', 'smg', 'rifle', 'shotgun', 'precision', 'heavy'], buy: 95,  lvl: 1 },
  extmag:    { name: 'Extended Mag',   slot: 'mag',    fits: ['pistol', 'smg', 'rifle', 'shotgun', 'precision'], buy: 75, lvl: 2 },
  drum:      { name: 'Drum Mag',       slot: 'mag',    fits: ['smg', 'rifle', 'shotgun'],               buy: 210, lvl: 4 },
};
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

export const HAND_W = { pistol: 1, smg: 2, rifle: 3, shotgun: 3, precision: 4, heavy: 5 };
export const KIT = { L: .6, H: .16, D: .32 };          // Bausatz-Karton (eine Waffe in Teilen)

// ---------- Ware: einheitliche Beschreibung jeder Art (Waffe, Bausatz, Mod, Munition) ----------
// key: 'w:falcon' (Waffe), 'k:falcon' (Bausatz), 'm:reddot' (Mod), 'a:a556' (Munition)
export function kindOf(key) {
  const [t, id] = key.split(':');
  if (t === 'w') { const w = WEAPONS[id]; return { t, id, name: w.name, L: w.L, H: w.H, D: w.D, rest: 'side', hand: HAND_W[w.cls], buy: w.buy, lvl: w.lvl, cls: w.cls }; }
  if (t === 'k') { const w = WEAPONS[id]; return { t, id, name: w.name, L: KIT.L * (w.L > .7 ? 1.75 : 1), H: KIT.H, D: KIT.D, rest: 'flat', hand: HAND_W[w.cls] + 1, buy: w.kit, lvl: w.lvl, cls: w.cls }; }
  if (t === 'm') { const m = MODS[id]; return { t, id, name: m.name, L: .16, H: .08, D: .06, rest: 'flat', hand: 1, buy: m.buy, lvl: m.lvl, slot: m.slot }; }
  if (t === 'a') { const a = AMMO[id]; return { t, id, name: a.name, L: a.L, H: a.H, D: a.D, rest: 'flat', hand: a.hand, buy: a.buy, lvl: a.lvl }; }
  throw new Error('unknown kind ' + key);
}
export const ALL_KEYS = [...WEAPON_IDS.map(i => 'w:' + i), ...WEAPON_IDS.map(i => 'k:' + i), ...MOD_IDS.map(i => 'm:' + i), ...AMMO_IDS.map(i => 'a:' + i)];
export const fitsMod = (wid, mid) => { const w = WEAPONS[wid], m = MODS[mid]; return !!w && !!m && m.fits.includes(w.cls) && w.mounts.includes(m.slot); };

// Abgelegte Maße: fx (längs), fz (Tiefe), fh (Höhe) nach dem Hinlegen
export function footprint(key) {
  const k = kindOf(key);
  return k.rest === 'side' ? { fx: k.L, fz: k.H, fh: k.D } : { fx: k.L, fz: k.D, fh: k.H };
}
// Wert für Auftragspreise: Waffe = Kaufpreis × 1,3 + Mods × 1,4; Munition × 1,35
export function valueOf(key, mods = []) {
  const k = kindOf(key), base = Math.round(k.buy * (k.t === 'w' ? 1.3 : 1.35));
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
};
export const CLIENT_IDS = Object.keys(CLIENTS);

export const LEVELS = [0, 150, 450, 1000, 1900, 3300, 5300, 8000, 12000, 17500];

// Ausbauten (Orte im Lager: Marken spot_<id> in hall.glb)
export const UPGRADES = {
  rack3:    { cost: 700,  lvl: 1 },
  rack4:    { cost: 1100, lvl: 2, need: 'rack3' },
  rack5:    { cost: 1600, lvl: 3, need: 'rack4' },
  rack6:    { cost: 2200, lvl: 4, need: 'rack5' },
  carry1:   { cost: 600,  lvl: 1 },
  carry2:   { cost: 1800, lvl: 3, need: 'carry1' },
  express:  { cost: 1000, lvl: 2 },
  driver:   { cost: 1400, lvl: 2 },
  bench2:   { cost: 1500, lvl: 2 },
  pack2:    { cost: 1200, lvl: 2 },
  pack3:    { cost: 2600, lvl: 4, need: 'pack2' },
  wall2:    { cost: 900,  lvl: 2 },
  range:    { cost: 2000, lvl: 2 },
  bigtruck: { cost: 3800, lvl: 3 },
  truck2:   { cost: 6000, lvl: 3 },
  truck3:   { cost: 9500, lvl: 5, need: 'truck2' },
  neon:     { cost: 2500, lvl: 2 },
};
export const UPGRADE_IDS = Object.keys(UPGRADES);

export const START_MONEY = 3500;
export const HAND_CAP = [6, 10, 16];
export const DELIVERY_DELAY = [10, 4];
export const TRUCK_FUEL = 1.2;
export const OFFER_COUNT = 4;
export const OFFER_REFRESH = 25;
export const OFFER_LIFE = 300;
export const CRATE_IN = { w: 1.12, d: .62, h: .44 };
export const SAVE_VERSION = 1;
