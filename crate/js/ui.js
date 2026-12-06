// Oberfläche: Ladebild, Titel- und Pausemenü, HUD, Laptop „CALIBER OS“, eigene Bestätigungsfenster, Meldungen.
// Schnittstelle (main.js): new UI(app) · bootProgress(p) · ready() · update(dt) · toast(text, kind) · openLaptop() · fatal(err) · play() · mode
// mode: 'boot' | 'menu' | 'play' | 'laptop' | 'pause'. Kein Pointer Lock (headless) → bleibt im Spiel; nur ein verlorener Lock (Esc) öffnet die Pause.
// Laptop: app.events('laptop', { open: true|false, d3 }) beim Öffnen/Schließen; d3 = Oberfläche liegt auf dem Büro-Bildschirm (laptop3d.js), sonst flach.
import { WEAPONS, MODS, AMMO, MOD_IDS, CLASSES, REGIONS, REGION_IDS, HOME, UPGRADES, LEVELS, kindOf, fitsMod, slotLabel, modSlotLabel,
  UPGRADE_CATS, STAFF, STAFF_IDS, CLIENTS, CLIENT_IDS, BULK, INSURE_PREMIUM, INSURE_REFUND, LAB_RECIPES, PRIME_Q, HEAT, SHOP, DAY, dayAt, dayStartAt,
  WEAPON_IDS, MAGS, MAG_IDS, MAG_OF, TUBE, AMMO_IDS, AMMO_BOX, VESTS, VEST_IDS, INGREDIENTS, INGREDIENT_IDS, BATCH_IDS, WARES, LAB_YIELD, LAB_HELP,
  LAB_STATIONS, CUT_Q, EMPTIES, HAND_CAP, BURGLARY, PLAYER_HP, TRUCK_EVENTS, DELIVERY_DELAY, ALL_KEYS, UPGRADE_IDS, needsOf, BUYER } from './data.js';
import { BIG } from './bulk.js';
import { SCRAP_RATE } from './recycle.js';
import { CONSUME, REFILL, DELIVERY } from './data.js';   // Handbuch „Pause“ (consume.js)
import * as SAVE from './save.js';
import { itemName, lineName } from './interact.js';
import { Tutorial } from './tutorial.js';
import { PcTour } from './pctour.js';
import { padCap, padManualRows, PAD, padText, padDom } from './gamepad.js';
import { getLang } from './i18n.js';
import { kindId } from './assets.js';
const OC_MAX = 4;   // so viele aktive Aufträge als volle Karte oben rechts, weitere als Zeile

// ---------- Helfer ----------
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const loc = () => getLang() === 'de' ? 'de-DE' : 'en-US';
const money = n => '$' + Math.round(n).toLocaleString(loc());
const signed = n => (n >= 0 ? '+' : '−') + money(Math.abs(n));
const clock = s => { s = Math.max(0, Math.ceil(s)); const h = Math.floor(s / 3600), m = Math.floor(s / 60) % 60, x = String(s % 60).padStart(2, '0'); return h ? `${h}:${String(m).padStart(2, '0')}:${x}` : `${m}:${x}`; };
const hours = s => { const m = Math.floor(s / 60); return m >= 60 ? `${Math.floor(m / 60)} h ${m % 60} min` : `${m} min`; };
const lvlOf = xp => { let l = 0; while (l < LEVELS.length && xp >= LEVELS[l]) l++; return Math.max(1, l); };
const cid3 = n => '#' + String(n).padStart(3, '0');
const $ = (root, sel) => root.querySelector(sel);
const DIST_MAX = Math.max(...Object.values(REGIONS).map(r => r.dist));      // Regler „max. Entfernung“ am Anschlag = alle
const CAT_IC = { hall: 'hall', carry: 'dolly', tools: 'drill', auto: 'robot', fleet: 'truck', lab: 'flask', shop: 'store', sec: 'lock', lux: 'gem' };
const ROLE_COL = { stocker: '#f2701c', fitter: '#2f5fa8', packer: '#8a8f96', trucker: '#b8322a', clerk: '#c0398a' };
// lab-ui: Labor-Stationen je Ausbau [Ausbau, Stationsart, Spot] und Symbole
const LAB_UPS = [['growbox1', 'growbox', 'spot_growbox_1'], ['growbox2', 'growbox', 'spot_growbox_2'], ['dryrack', 'dryrack'], ['reactor', 'reactor'], ['press', 'press'], ['packtable', 'packtable'], ['stash', 'stash'],
  ['extractor', 'extractor'], ['shroom', 'shroom'], ['mixer', 'mixer'], ['sprinkler', 'sprinkler'], ['vacuum', 'vacuum'], ['analyzer', 'analyzer'], ['climate', 'climate']];
const ST_IC = { growbox: 'leaf', dryrack: 'dry', reactor: 'flask', press: 'press', packtable: 'bag', stash: 'hatch',
  extractor: 'flask', shroom: 'leaf', mixer: 'flask', sprinkler: 'drop', vacuum: 'bag', analyzer: 'star', climate: 'fan' };
const isLabKey = k => /^[ibd]:/.test(k);
// Handbuch: Abschnitte [id, Symbol] (Texte man.sec.<id>)
const MAN_SECS = [['keys', 'keyb'], ['flow', 'doc'], ['order', 'cart'], ['bench', 'wrench'], ['lab', 'flask'], ['shop', 'store'], ['storage', 'crate'],
  ['staff', 'user'], ['defense', 'shield'], ['vault', 'lock'], ['break', 'coffee'], ['style', 'brush'], ['tips', 'star']];   // break: Pausenecke (consume.js)
const HOLD_IC = { customs: 'idcard', breakdown: 'wrench', robbery: 'warn', hold: 'clock' };

// Strich-Symbole (24er Raster)
const IC = {
  crown: '<path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z"/><path d="M5 19h14"/>',
  gem: '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M9 3l3 18 3-18"/>',
  car: '<path d="M3 15l2-6h14l2 6v4H3z"/><path d="M6 9l2-4h8l2 4"/><circle cx="7" cy="17" r="1.6"/><circle cx="17" cy="17" r="1.6"/>',
  dice: '<rect x="3" y="3" width="18" height="18" rx="4"/><circle cx="8.5" cy="8.5" r="1.2"/><circle cx="15.5" cy="15.5" r="1.2"/><circle cx="12" cy="12" r="1.2"/>',
  brush: '<rect x="3" y="3" width="14" height="6" rx="1.5"/><path d="M17 6h3v6h-9v3"/><rect x="9.5" y="15" width="3" height="6" rx="1"/>',
  truck: '<path d="M2 6h11v10H2zM13 9h4.5L21 12.5V16h-8z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
  crate: '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
  cart: '<path d="M2 3h3l2.5 11h11L21 6H6.2"/><circle cx="9" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/>',
  map: '<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>',
  wrench: '<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-4-4 8-8z" transform="translate(-3 -3)"/><path d="M4 20l6-6"/>',
  book: '<path d="M4 4h7a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-5a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h5z"/>',
  doc: '<path d="M6 2h9l4 4v16H6z"/><path d="M14 2v5h5M9 12h7M9 16h7"/>',
  lock: '<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
  check: '<path d="M4 12.5l5 5L20 6.5"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  save: '<path d="M4 4h13l3 3v13H4z"/><path d="M8 4v5h8V4M8 20v-6h8v6"/>',
  folder: '<path d="M3 6h6l2 2h10v11H3z"/>',
  gear: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
  trash: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
  down: '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
  up: '<path d="M12 15V3M7 8l5-5 5 5M4 20h16"/>',
  play: '<path d="M7 4l13 8-13 8z"/>',
  plus: '<path d="M12 5v14M5 12h14"/>',
  minus: '<path d="M5 12h14"/>',
  star: '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
  home: '<path d="M3 11l9-7 9 7v9H3z"/><path d="M9 20v-6h6v6"/>',
  pin: '<path d="M12 21s-6-6.2-6-11a6 6 0 0 1 12 0c0 4.8-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
  warn: '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 17.5v.5"/>',
  back: '<path d="M15 5l-7 7 7 7"/>',
  power: '<path d="M12 3v8"/><path d="M6.3 7.3a8 8 0 1 0 11.4 0"/>',
  // ui2: Ausbau-Kategorien, Personal, Software, Flotte
  user: '<circle cx="12" cy="7.5" r="3.8"/><path d="M4.5 21c.6-4.4 3.6-7 7.5-7s6.9 2.6 7.5 7"/>',
  shield: '<path d="M12 3l8 3v6c0 4.6-3.4 8-8 9-4.6-1-8-4.4-8-9V6z"/>',
  chip: '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2.5v3.5M15 2.5v3.5M9 18v3.5M15 18v3.5M2.5 9h3.5M2.5 15h3.5M18 9h3.5M18 15h3.5"/>',
  hall: '<path d="M2 10l10-6 10 6v11H2z"/><path d="M6 21v-8h12v8M6 17h12"/>',
  dolly: '<path d="M6 3v15h13"/><path d="M3 3h3"/><rect x="9" y="7" width="8" height="8"/><circle cx="7.5" cy="20" r="1.8"/><circle cx="17.5" cy="20" r="1.8"/>',
  drill: '<path d="M3 7h11v6H3z"/><path d="M14 9h3l4 1-4 1h-3"/><path d="M6 13l-1.2 8h4.4L10 13"/>',
  robot: '<path d="M3 21h9M7.5 21v-4l5-7 4.5 3"/><circle cx="7.5" cy="17" r="1.6"/><circle cx="12.5" cy="10" r="1.6"/><path d="M17 13l3-2.5M17 13l2.5 3"/>',
  coffee: '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10.5h1.5a2.5 2.5 0 0 1 0 5H16M8 3v3M12 3v3"/>',
  idcard: '<rect x="3" y="5" width="18" height="14" rx="1.5"/><circle cx="9" cy="11" r="2.2"/><path d="M5.5 16c.6-1.6 1.9-2.4 3.5-2.4s2.9.8 3.5 2.4M15 10h3.5M15 13.5h3.5"/>',
  cycle: '<path d="M20 11a8 8 0 0 0-14.3-4.6L4 8.5M4 3.5v5h5M4 13a8 8 0 0 0 14.3 4.6l1.7-2.1M20 20.5v-5h-5"/>',
  filter: '<path d="M3 4h18l-7 8.5V19l-4 2v-8.5z"/>',
  bolt: '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
  // lab-ui: Labor, Laden, Hitze
  flask: '<path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
  store: '<path d="M3 9l1.5-5h15L21 9z"/><path d="M3 9v1.5a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0V9"/><path d="M5 13.5V21h14v-7.5M10 21v-5h4v5"/>',
  flame: '<path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 2.5-5 .3 1.8 1.2 2.8 2.5 3-.5-3 0-5.5 0-8z"/>',
  leaf: '<path d="M5 19c0-8 5-13 14-14-1 9-6 14-14 14z"/><path d="M5 19l8-8"/>',
  bag: '<path d="M6 8h12l-1 13H7z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
  hatch: '<rect x="4" y="4" width="16" height="16" rx="1"/><path d="M4 12h16M10 16h4"/>',
  drop: '<path d="M12 3c3 4 6 8 6 11a6 6 0 0 1-12 0c0-3 3-7 6-11z"/>',
  fan: '<circle cx="12" cy="12" r="2"/><path d="M12 10c0-4 1-7 4-7 2 0 2 3-2 7M14 12c4 0 7 1 7 4 0 2-3 2-7-2M12 14c0 4-1 7-4 7-2 0-2-3 2-7M10 12c-4 0-7-1-7-4 0-2 3-2 7 2"/>',
  dry: '<path d="M4 3v18M20 3v18M4 7h16M4 14h16"/><path d="M8 7v4M12 7v5M16 7v4M8 14v4M12 14v5M16 14v4"/>',
  press: '<path d="M6 3h12v4H6zM12 7v5M8 12h8v3H8zM4 21h16M7 18h10"/>',
  siren: '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M4 18h16v3H4zM12 2v2M4.2 5.2l1.4 1.4M19.8 5.2l-1.4 1.4"/>',
  keyb: '<rect x="2" y="6" width="20" height="12" rx="1.5"/><path d="M6 10h1M10 10h1M14 10h1M18 10h1M6 14h1M17 14h1M10 14h4"/>',
  coin: '<circle cx="12" cy="12" r="9"/><path d="M14.8 8.6c-.6-.9-1.6-1.4-2.8-1.4-1.7 0-2.9.9-2.9 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.3-3.1 2.3-1.3 0-2.4-.6-3-1.6M12 5.5v1.7M12 16.8v1.7"/>',
};
const ic = (n, c = '') => `<svg class="ic ${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${IC[n] || ''}</svg>`;
// Maus-Symbol mit hervorgehobener Taste
const mouse = s => `<svg class="mouse" viewBox="0 0 16 22"><rect x="1.5" y="1.5" width="13" height="19" rx="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 1.5V9M1.5 9h13" stroke="currentColor" stroke-width="1.3"/><path d="${s === 'L' ? 'M7.3 2.3V8.3H2.3A5.6 5.6 0 0 1 7.3 2.3Z' : 'M8.7 2.3V8.3H13.7A5.6 5.6 0 0 0 8.7 2.3Z'}" fill="#e7b21e"/></svg>`;
// mit Controller: Knopf-Symbole (gamepad.js padCap), sonst Maus/Tastenkappe
const kcap = k => k === 'LMB' ? mouse('L') : k === 'RMB' ? mouse('R') : `<kbd${k.length > 1 ? ' class="w"' : ''}>${esc(k)}</kbd>`;
const cap = k => padCap(k) || kcap(k);

export class UI {
  constructor(app) {
    this.app = app; this.mode = 'boot'; this.page = null; this.tab = 'contracts';
    this.cart = {}; this.shopCat = 'k'; this.shopQ = ''; this.shopSel = null; this.lockedOnce = false; this.locked = false;
    this.moneyShown = null; this.moneyTarget = null; this.hudT = 0; this.ltT = 0; this.orbitA = 0; this.pauseAt = 0; this.cache = {};
    this.upCat = 'hall'; this.tripLog = []; this.reoSel = '';
    this.heatHist = []; this.rev = null; this.raidT = 0;      // lab-ui: Hitze-Verlauf (Spielzeit), Umsatz heute, Razzia-Banner
    this.el = document.getElementById('ui');
    this.el.innerHTML = `
      <div id="boot"><div class="boot-in"><div class="logo big"><span>CRATE</span><em>&amp;</em><span>CALIBER</span></div>
        <div class="boot-bar"><i></i></div><div class="boot-txt"></div></div></div>
      <div id="menu" hidden><div class="menu-shade"></div><aside class="menu-side"></aside><section class="menu-page" hidden></section><div class="menu-foot"></div></div>
      <div id="hud" hidden>
        <div class="hud-tl"><div class="h-money"><small></small><b>$0</b><em></em></div>
          <div class="h-rep"><span class="h-lvl">1</span><div class="h-rep-r"><small></small><div class="h-bar"><i></i></div></div></div>
          <div class="h-row"><span class="h-clock"></span><div class="h-heat" hidden><span class="hh-ic"></span><small></small><div class="hh-bar"><i></i><u></u><u></u></div><b></b></div></div>
          <div class="h-wage" hidden><span></span><em></em></div><div class="h-strike" hidden></div></div>
        <div class="h-raid" hidden></div>
        <div class="h-obj" hidden></div>
        <div class="h-side"></div>
        <div class="cross"><i></i><i></i><i></i><i></i><b></b></div>
        <div class="h-prompt"></div>
        <div class="h-hand"></div>
        <div class="h-lock" hidden></div>
      </div>
      <div id="laptop" hidden><div class="lt-frame"><div class="lt-screen">
        <header class="lt-top"><div class="lt-logo">CALIBER<b>OS</b></div><nav class="lt-tabs"></nav><div class="lt-stat"></div>
          <button class="lt-x lt-help" data-act="tourStart" title="${esc(app.t('tour.btn'))}"><b>?</b></button>
          <button class="lt-x" data-act="ltClose">${ic('x')}<span>ESC</span></button></header>
        <main class="lt-body"></main><div class="lt-scan"></div></div></div></div>
      <div id="modal" hidden></div>
      <div id="toasts"></div>
      <input type="file" id="fileIn" accept=".json,application/json" hidden>`;
    this.$ = sel => $(this.el, sel);
    this.tut = new Tutorial(app, this); this.tour = new PcTour(app, this);
    // Klicks/Eingaben (Ereignis-Delegation)
    this.el.addEventListener('click', e => { const b = e.target.closest('[data-act]'); if (b && !b.disabled) { this.act(b.dataset.act, b.dataset, b, e); } });
    this.el.addEventListener('input', e => this.onInput(e.target, false));
    this.el.addEventListener('change', e => this.onInput(e.target, true));
    this.el.addEventListener('mouseover', e => { const it = e.target.closest('[data-sel]'); if (it && it.dataset.sel !== this.shopSel) { this.shopSel = it.dataset.sel; this.renderInfo(); } });
    this.$('#fileIn').addEventListener('change', e => this.importFile(e.target.files?.[0]));
    addEventListener('keydown', e => this.onKey(e));
    document.addEventListener('pointerlockchange', () => {
      const on = !!document.pointerLockElement;
      if (on) { this.locked = true; this.lockedOnce = true; return; }
      const had = this.locked; this.locked = false;
      if (had && this.mode === 'play') this.openPause();
    });
    app.renderer.domElement.addEventListener('mousedown', () => { if (this.mode === 'play' && !this.locked) app.player?.lock(); });
    app.on((name, d) => this.onEvent(name, d));
    this.bootTxt();
  }

  // ---------- Start ----------
  bootTxt() { const b = this.$('.boot-txt'); if (b) b.textContent = this.app.t('boot.loading'); }
  bootProgress(p) { const i = this.$('.boot-bar i'); if (i) i.style.width = Math.round(p * 100) + '%'; }
  ready() {
    const b = this.$('#boot'); b.classList.add('out'); setTimeout(() => b.remove(), 700);
    this.applyLangDom(); this.showMenu();
  }
  fatal(e) {
    this.mode = 'fatal';
    this.el.innerHTML = `<div id="fatal"><div class="logo"><span>CRATE</span><em>&amp;</em><span>CALIBER</span></div><h2>${esc(this.app.t('fatal.title'))}</h2>
      <p>${esc(this.app.t('fatal.text'))}</p><pre>${esc(e?.stack || e)}</pre></div>`;
  }

  // ---------- Modi ----------
  // Laptop verlassen (egal wohin): Ereignis für Hände/Tutorial
  leaveLaptop() { if (this.mode === 'laptop') this.app.events('laptop', { open: false, d3: !!this.app.laptop3d?.active }); }
  showMenu() {
    this.leaveLaptop(); this.mode = 'menu'; this.page = null; this.app.pause(true);
    this.$('#hud').hidden = true; this.$('#laptop').hidden = true;
    const m = this.$('#menu'); m.hidden = false; m.classList.remove('pause');
    if (this.app.interact) this.app.interact.view.visible = false;
    const c = this.app.camera; this.orbitA = Math.atan2(c.position.z, c.position.x) || 0;
    this.renderMenu(); this.app.audio?.mood?.('menu');
  }
  play() {
    const a = this.app;
    this.leaveLaptop(); this.mode = 'play'; this.page = null;
    this.$('#menu').hidden = true; this.$('#hud').hidden = false; this.closeModal(false);
    if (!a.laptop3d?.active) this.$('#laptop').hidden = true;   // 3D: bleibt während der Rückfahrt auf dem Bildschirm (laptop3d blendet aus)
    if (a.player) { a.player.enabled = true; a.player.keys = {}; }
    if (a.interact) a.interact.view.visible = true;
    a.pause(false); a.started = true; a.player?.lock();
    document.activeElement?.blur?.(); this.hudT = 99; this.app.audio?.mood?.('play');
  }
  openPause() {
    if (this.mode === 'pause' || this.mode === 'menu' || this.mode === 'boot') return;
    this.leaveLaptop(); this.mode = 'pause'; this.page = null; this.pauseAt = performance.now();
    this.app.pause(true); this.$('#laptop').hidden = true;
    const m = this.$('#menu'); m.hidden = false; m.classList.add('pause');
    this.renderMenu(); this.app.audio?.play('ui_click');
  }
  openLaptop() {
    if (this.mode !== 'play' && this.mode !== 'laptop') return;
    const a = this.app, again = this.mode === 'laptop'; this.mode = 'laptop';
    if (a.player) { a.player.enabled = false; a.player.keys = {}; }
    a.player?.unlock();
    const want = this.tut.tab(); if (want) this.tab = want;
    const L = this.$('#laptop'), d3 = a.laptop3d?.open?.() || false;   // 3D: Kamera fährt vor den Büro-Bildschirm, Oberfläche liegt darauf
    L.hidden = false;
    if (!d3) { L.classList.remove('in'); void L.offsetWidth; L.classList.add('in'); }
    else if (a.interact?.view) a.interact.view.visible = false;
    this.renderLaptop(); if (!again) { a.audio?.play('ui_ok'); a.events('laptop', { open: true, d3 }); this.tour.onOpen(); }
  }
  closeLaptop() { if (this.mode !== 'laptop') return; this.app.audio?.play('ui_click'); this.play(); }

  // ---------- Tastatur ----------
  onKey(e) {
    if (this.modal) { if (e.code === 'Escape') { e.preventDefault(); this.closeModal(false); } else if (e.code === 'Enter') { e.preventDefault(); this.closeModal(true); } return; }
    const typing = e.target?.tagName === 'INPUT' && e.target.type === 'search';
    if (e.code === 'Tab') {
      e.preventDefault();
      if (this.mode === 'play') this.openLaptop(); else if (this.mode === 'laptop') this.closeLaptop();
      return;
    }
    if (this.mode === 'laptop' && !typing && this.tour.key(e)) return;   // PC-Führung: → / Enter / ←
    if (e.code !== 'Escape') return;
    if (this.mode === 'laptop') { if (typing && e.target.value) return; this.closeLaptop(); }
    else if (this.mode === 'pause') { if (performance.now() - this.pauseAt < 450) return; if (this.page) this.setPage(null); else this.play(); }
    else if (this.mode === 'menu') { if (this.page) this.setPage(null); }
    else if (this.mode === 'play' && !document.pointerLockElement) this.openPause();
  }

  // ---------- Aktionen ----------
  async act(a, ds, btn) {
    const app = this.app, t = app.t;
    if (a !== 'tab' && a !== 'cat' && a !== 'sel') app.audio?.play('ui_click');
    if (this.extActs?.[a]) { await this.extActs[a](ds, btn); if (this.mode === 'laptop') this.renderLaptop(); return; }   // Knöpfe anderer Module (ev_board.js)
    switch (a) {
      // Menü
      case 'continue': { const s = SAVE.last() && app.hasSave(SAVE.last()) ? SAVE.last() : 'auto'; if (app.load(s)) this.play(); else this.toast(t('load.fail'), 'bad'); break; }
      case 'new': {
        if (this.anySave() && !await this.confirm({ title: t('conf.newTitle'), text: t('conf.newText'), ok: t('menu.new'), danger: true })) return;
        app.newGame(); this.play(); break;
      }
      case 'page': this.setPage(ds.p); break;
      case 'manSec': { this.manSec = ds.s; const box = this.$('.pg-manual'); if (box) { box.innerHTML = this.pageManual(); const b = $(box, '.man-body'); if (b) b.scrollTop = 0; } break; }   // Handbuch: Abschnitt wechseln
      case 'coop': await app.coop?.act(ds); break;   // Koop-Seite (coop.js)
      case 'resume': this.play(); break;
      case 'mainmenu': {
        if (app.coop?.guest) { if (await this.confirm({ title: t('coop.leave'), text: t('coop.leaveQ'), ok: t('coop.leave'), danger: true })) app.coop.leave(); return; }
        if (!await this.confirm({ title: t('conf.menuTitle'), text: t(app.coop?.host ? 'coop.menuQ' : 'conf.menuText'), ok: t('menu.mainmenu') })) return;
        app.save('auto'); app.coop?.leave(); this.showMenu(); break;
      }
      case 'skipTut': {
        if (!await this.confirm({ title: t('conf.skipTitle'), text: t('conf.skipText'), ok: t('tut.skip') })) return;
        this.tut.skip(); this.renderMenu(); if (this.mode === 'laptop') this.renderLaptop(); break;
      }
      // Spielstände
      case 'slotLoad': {
        if (this.mode === 'pause' && !await this.confirm({ title: t('conf.loadTitle'), text: t('conf.loadText'), ok: t('load.load') })) return;
        if (app.load(ds.slot)) { this.toast(t('load.loaded', { slot: this.slotName(ds.slot) }), 'good'); this.play(); } else this.toast(t('load.fail'), 'bad');
        break;
      }
      case 'slotSave': {
        if (app.hasSave(ds.slot) && !await this.confirm({ title: t('conf.overTitle'), text: t('conf.overText', { slot: this.slotName(ds.slot) }), ok: t('load.overwrite'), danger: true })) return;
        if (app.save(ds.slot)) { this.toast(t('load.saved', { slot: this.slotName(ds.slot) }), 'good'); app.audio?.play('ui_ok'); } else this.toast(t('load.saveFail'), 'bad');
        this.renderPage(); break;
      }
      case 'slotDel': {
        if (!await this.confirm({ title: t('conf.delTitle'), text: t('conf.delText', { slot: this.slotName(ds.slot) }), ok: t('load.delete'), danger: true })) return;
        SAVE.remove(ds.slot); this.toast(t('load.deleted'), ''); this.renderMenu(); break;
      }
      case 'slotExport': { const d = SAVE.read(ds.slot); if (d) SAVE.download(d); break; }
      case 'exportCur': app.exportSave(); break;
      case 'import': this.$('#fileIn').value = ''; this.$('#fileIn').click(); break;
      // Einstellungen
      case 'quality': app.settings.quality = ds.v; app.applySettings(); this.renderPage(); break;
      case 'gfx': app.settings[ds.k] = ds.v === '1'; app.applySettings(); this.renderPage(); break;   // Atmosphäre-Schalter (post.js GFX_DEF)
      case 'padSet': app.settings[ds.k] = ds.v === '1'; SAVE.saveSettings(app.settings); this.renderPage(); if (ds.k === 'padRumble' && ds.v === '1') app.pad?.rumble(.4, .4, 180); break;   // Controller (gamepad.js)
      case 'gfxs': app.settings[ds.k] = ds.v; app.applySettings(); this.renderPage(); break;   // Auswahl-Schalter (z. B. Kantenglättung aa)
      case 'lang': app.setLang(ds.v); app.settings.lang = ds.v; SAVE.saveSettings(app.settings); this.relabel(); break;
      // Laptop
      case 'ltClose': this.closeLaptop(); break;
      case 'tab': this.tab = ds.tab; app.audio?.play('ui_click'); this.renderLaptop(); break;
      case 'tourStart': this.tour.start(); break;
      case 'tourNext': this.tour.next(); break;
      case 'tourBack': this.tour.back(); break;
      case 'tourSkip': this.tour.finish(); break;
      case 'accept': {
        const r = await app.acceptOffer(+ds.id);   // await: im Koop als Gast eine Anfrage an den Host
        if (r.ok) this.toast(t('lt.accepted', { n: cid3(r.contract.id) }), 'good');
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'cancelC': {
        if (!await this.confirm({ title: t('conf.cancelTitle'), text: t('conf.cancelText', { n: cid3(+ds.id) }), ok: t('lt.cancel'), danger: true })) return;
        const r = await app.cancelContract(+ds.id);
        this.toast(r.ok ? t('lt.cancelled') : this.err(r.err), r.ok ? '' : 'bad'); this.renderLaptop(); break;
      }
      case 'assign': { const c = app.eco.contract(+ds.id), who = c?.who === ds.who ? '' : ds.who; app.coop?.assign(+ds.id, who); app.audio?.play('ui_click'); this.renderLaptop(); break; }   // gleicher Name nochmal = freigeben
      case 'cat': this.shopCat = ds.c; app.audio?.play('ui_click'); this.renderLaptop(); break;
      case 'sel': this.shopSel = ds.sel; this.renderInfo(); break;
      case 'add': case 'sub': {
        const k = ds.key, n = (this.cart[k] || 0) + (a === 'add' ? (ds.n ? +ds.n : 1) : -1);
        if (n > 0) this.cart[k] = Math.min(99, n); else delete this.cart[k];
        this.shopSel = k; this.renderCart(); this.renderShopGrid(); break;
      }
      case 'clearCart': this.cart = {}; this.renderCart(); this.renderShopGrid(); break;
      case 'need': { const add = this.needCart(ds.kits === '1'); if (!Object.keys(add).length) { this.toast(t('lt.needNone'), 'info'); break; } for (const [k, q] of Object.entries(add)) this.cart[k] = (this.cart[k] || 0) + q; this.renderCart(); this.renderShopGrid(); break; }
      case 'order': {
        const r = await app.order(this.cart);
        if (r.ok) { this.cart = {}; this.toast(t('lt.ordered', { n: clock(r.order.at - app.eco.S.time) }), 'money'); }
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'dispatch': {
        const r = await app.dispatchTruck(+ds.i);
        if (r.ok) { this.toast(t('toast.dispatched', { n: r.n }), 'good'); app.events('dispatched', { via: 'laptop' }); }
        else { const k = 'toast.dispatch.' + r.err, s = r.err && t(k, r); this.toast(s && s !== k ? s : this.err(r.err), 'bad'); app.audio?.play('deny'); }   // Holzkisten/Unordnung: genaue Meldung
        this.renderLaptop(); break;
      }
      case 'upgrade': {
        const r = await app.buyUpgrade(ds.id);
        if (r.ok) this.toast(t('lt.upBought', { name: t('up.' + ds.id) }), 'level'); else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      // ui2: Ausbau-Filter, Reiterwechsel, Personal, Software-Regeln
      case 'upCat': this.upCat = ds.c; this.renderLaptop(); break;
      case 'gotoTab': this.tab = ds.tab; if (ds.c) this.upCat = ds.c; this.renderLaptop(); break;
      case 'hire': case 'fire': {
        const role = ds.role, S0 = STAFF[role], name = t('staff.role.' + role), hire = a === 'hire';
        const ok = await this.confirm(hire
          ? { title: t('ui2.stf.confHireT', { name }), text: t('ui2.stf.confHire', { cost: money(S0.hire), wage: money(S0.wage) }), ok: t('ui2.stf.hire') }
          : { title: t('ui2.stf.confFireT', { name }), text: t('ui2.stf.confFire', { cost: money(S0.hire) }), ok: t('ui2.stf.fire'), danger: true });
        if (!ok) return;
        const r = await (hire ? app.eco.hire(role) : app.eco.fire(role));
        if (r.ok) { app.refresh(); app.events(hire ? 'hire' : 'fire', { role }); this.toast(t(hire ? 'ui2.stf.hired' : 'ui2.stf.fired', { name }), hire ? 'good' : ''); }
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'rule': {
        const R = app.eco.rules(), n = ds.rule;
        const r = n === 'insure' ? app.eco.setRule('insure', !R.insure) : app.eco.setRule(n, { [ds.k]: !R[n][ds.k] });
        if (!r.ok) this.toast(this.err(r.err), 'bad');
        this.renderLaptop(); break;
      }
      case 'ruleClient': {
        const A = app.eco.rules().accept, c = ds.c, list = A.clients.includes(c) ? A.clients.filter(x => x !== c) : [...A.clients, c];
        app.eco.setRule('accept', { clients: list }); this.renderLaptop(); break;
      }
      case 'reoAdd': {
        const k = this.$('#reoSel')?.value || this.reoSel; if (!k) { this.toast(t('err.empty'), 'bad'); break; }
        app.eco.setRule('reorder', { [k]: app.eco.rules().reorder[k] || 5 }); this.reoSel = ''; this.renderLaptop(); break;
      }
      case 'reoStep': {
        const k = ds.key, cur = app.eco.rules().reorder[k] || 0;
        app.eco.setRule('reorder', { [k]: Math.max(1, Math.min(999, cur + +ds.n)) }); this.renderLaptop(); break;
      }
      case 'reoDel': app.eco.setRule('reorder', { [ds.key]: 0 }); this.renderLaptop(); break;
      // lab-ui: Zutaten bestellen (Großhandel › Labor-Bedarf), Bestechung mit eigener Bestätigung
      case 'labOrder': this.tab = 'shop'; this.shopCat = 'i'; this.renderLaptop(); break;
      case 'bribe': {
        const eco = app.eco, cost = eco.bribeCost(), drop = Math.round(Math.min(eco.heat(), HEAT.bribe.drop));
        if (!(eco.heat() > 0)) { this.toast(t('lu.noHeat'), 'info'); break; }
        if (!await this.confirm({ title: t('lu.bribeT'), text: t('lu.bribeQ', { cost: money(cost), n: drop }), ok: t('lu.bribe') })) return;
        const r = await (app.bribe ? app.bribe() : eco.bribe());
        if (r?.ok) { this.toast(t('lu.bribed', { n: Math.round(r.drop) }), 'money'); this.sampleHeat(true); }
        else { this.toast(this.err(r?.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
    }
    void btn;
  }
  err(code) { const k = 'err.' + (code || 'x'), s = this.app.t(k); return s === k ? this.app.t('err.x') : s; }
  onInput(el, done) {
    const a = this.app;
    if (el.dataset.set) {
      const k = el.dataset.set, v = +el.value; a.settings[k] = v;
      const out = el.closest('.set-row')?.querySelector('output'); if (out) out.textContent = this.setFmt(k, v);
      el.style.setProperty('--p', ((v - +el.min) / (+el.max - +el.min) * 100).toFixed(1) + '%');
      if (k === 'sens' && a.player) a.player.sens = v;
      if (k === 'fov') { a.camera.fov = v; a.camera.updateProjectionMatrix(); }
      if (k === 'vol' || k === 'music') a.audio?.setVolume(a.settings.vol, a.settings.music);
      if (done) { SAVE.saveSettings(a.settings); if (k === 'vol') a.audio?.play('pick'); }
    }
    if (el.id === 'shopQ') { this.shopQ = el.value; this.renderShopGrid(); }
    if (el.dataset.extin) this.extInputs?.[el.dataset.extin]?.(el, done);   // Eingaben anderer Module (custom.js: Firmenname)
    if (el.id === 'reoSel') this.reoSel = el.value;
    // lab-ui: Preisregler im Laden – beim Ziehen Anzeige, beim Loslassen Preis setzen
    if (el.dataset.sp) {
      const k = el.dataset.sp, f = +el.value, row = el.closest('.sp-row'), base = a.eco.shopBase(k);
      el.style.setProperty('--p', ((f - +el.min) / (+el.max - +el.min) * 100).toFixed(1) + '%');
      if (row) { const o = $(row, 'output'); if (o) o.textContent = Math.round(f * 100) + ' %'; const u = $(row, '.sp-unit b'); if (u) u.textContent = money(Math.round(base * f)); }
      if (done) { const r = a.eco.setShopPrice(k, f); if (r.ok) { a.audio?.play('ui_click'); a.events('shopPrice', { key: k, f: r.f }); } else this.toast(this.err(r.err), 'bad'); this.renderLaptop(); }
    }
    // Software-Regler: beim Ziehen nur Anzeige, beim Loslassen Regel setzen
    if (el.dataset.rule) {
      const v = +el.value, k = el.dataset.k, out = el.closest('.sw-row')?.querySelector('output');
      el.style.setProperty('--p', ((v - +el.min) / (+el.max - +el.min) * 100).toFixed(1) + '%');
      if (out) out.textContent = this.ruleFmt(k, v);
      if (done) { a.eco.setRule(el.dataset.rule, { [k]: this.ruleVal(k, v) }); a.audio?.play('ui_click'); this.renderLaptop(); }
    }
  }
  // Reglerwert → Regelwert / Anzeige (max. Entfernung am Anschlag = alle Regionen)
  ruleVal(k, v) { return k === 'maxDist' && v >= DIST_MAX ? 999 : v; }
  ruleFmt(k, v) { return k === 'wait' ? clock(v) : k === 'minPay' ? money(v) : v >= DIST_MAX ? this.app.t('ui2.sw.any') : this.app.t('ui2.sw.km', { n: v }); }
  async importFile(f) {
    if (!f) return;
    const ok = await this.app.importSave(f);
    if (ok) { this.toast(this.app.t('load.imported'), 'good'); this.play(); } else this.toast(this.app.t('load.importFail'), 'bad');
  }
  anySave() { return SAVE.SLOTS.some(s => this.app.hasSave(s)); }
  slotName(s) { return s === 'auto' ? this.app.t('slot.auto') : s === 'coop' ? this.app.t('slot.coop') : this.app.t('slot.n', { n: s }); }

  // ---------- Bestätigungsfenster ----------
  confirm({ title, text, ok, cancel, danger }) {
    const t = this.app.t, m = this.$('#modal');
    this.closeModal(false);
    m.innerHTML = `<div class="dlg${danger ? ' danger' : ''}"><div class="dlg-stripe"></div><h3>${ic(danger ? 'warn' : 'doc')}${esc(title)}</h3><p>${esc(text)}</p>
      <div class="dlg-btns"><button class="btn ghost" data-m="0">${esc(cancel || t('ui.cancel'))}</button><button class="btn ${danger ? 'red' : 'hz'}" data-m="1">${esc(ok || t('ui.ok'))}</button></div></div>`;
    m.hidden = false;
    return new Promise(res => {
      this.modal = res;
      m.onclick = e => { const b = e.target.closest('[data-m]'); if (b) this.closeModal(b.dataset.m === '1'); else if (e.target === m) this.closeModal(false); };
      setTimeout(() => m.querySelector('[data-m="1"]')?.focus(), 30);
    });
  }
  closeModal(v) { const r = this.modal; this.modal = null; const m = this.$('#modal'); if (m) { m.hidden = true; m.innerHTML = ''; } if (r) { this.app.audio?.play(v ? 'ui_ok' : 'ui_click'); r(v); } }

  // ---------- Meldungen ----------
  toast(text, kind = '') {
    const box = this.$('#toasts'); if (!box) return;
    for (const c of box.children) if (c.dataset.txt === text && !c.classList.contains('out')) return;   // gleiche Meldung steht schon da (Automaten, Personal) → nicht doppelt stapeln
    const icn = { good: 'check', bad: 'warn', money: 'cart', level: 'star', info: 'clock' }[kind] || 'doc';
    const d = document.createElement('div'); d.className = 'toast ' + kind; d.dataset.txt = text; d.innerHTML = `${ic(icn)}<span>${padText(esc(text))}</span>`;
    box.appendChild(d);
    while (box.children.length > 5) box.firstChild.remove();
    setTimeout(() => { d.classList.add('out'); setTimeout(() => d.remove(), 400); }, kind === 'level' ? 4800 : 3600);
  }

  // ---------- Ereignisse ----------
  onEvent(name, d) {
    if (name === 'newGame' || name === 'loaded') { this.moneyTarget = null; this.moneyShown = null; this.cart = {}; this.hudT = 99; }
    if (name === 'levelUp') { const b = this.$('.h-lvl'); if (b) { b.classList.remove('up'); void b.offsetWidth; b.classList.add('up'); } }
    if (name === 'newGame' || name === 'loaded') { this.tripLog = []; this.heatHist = []; this.rev = null; this.raidT = 0; const r = this.$('.h-raid'); if (r) r.hidden = true; }
    const t = this.app.t;
    // lab-ui: Hitze-Warnung (Polizei-Modul meldet selbst), Razzia-Banner, Miete/Strom gebucht
    if (name === 'heatWarn') {
      const h = this.$('.h-heat'); if (h) { h.classList.remove('flash'); void h.offsetWidth; h.classList.add('flash'); }
      if (!this.app.police) this.toast(t('police.warn'), 'bad');
      this.hudT = 99;
    }
    if (name === 'raid') {
      const b = this.$('.h-raid');
      if (b) { b.innerHTML = `${ic('siren')}<div><b>${esc(t('lu.raid.t'))}</b><span>${esc(t('lu.raid.s', { n: money(d?.fine || 0) }))}</span></div>`; b.hidden = false; b.classList.remove('in'); void b.offsetWidth; b.classList.add('in'); }
      this.raidT = 7; if (!this.app.police) { this.toast(t('police.raid', { n: Math.round(d?.fine || 0) }), 'bad'); this.app.audio?.play('deny'); }
      this.sampleHeat(true);
    }
    if (name === 'costs' && d?.n) {
      const w = this.$('.h-wage'), em = w && $(w, 'em');
      if (em && !w.hidden) { em.textContent = t('lu.hud.costPaid', { n: '−' + money(d.n) }); em.classList.remove('show'); void em.offsetWidth; em.classList.add('show'); w.classList.remove('pulse'); void w.offsetWidth; w.classList.add('pulse'); }
    }
    // Lohn gebucht → kleiner Puls unter dem Konto
    if (name === 'wage' && d?.n) {
      const w = this.$('.h-wage'), em = w && $(w, 'em');
      if (em) { em.textContent = t('ui2.hud.paid', { n: '−' + money(d.n) }); em.classList.remove('show'); void em.offsetWidth; em.classList.add('show'); w.classList.remove('pulse'); void w.offsetWidth; w.classList.add('pulse'); }
    }
    if (name === 'strike') { this.toast(t(d?.on ? 'ui2.strike.on' : 'ui2.strike.off'), d?.on ? 'bad' : 'good'); if (d?.on) this.app.audio?.play('deny'); this.hudT = 99; }
    // Vorfall unterwegs: Meldung + Logbuch (Bücher, Flotte)
    if (name === 'tripEvent' && d?.truck) {
      const tr = d.truck, n = tr.id + 1, e = { t: this.app.eco.S.time, n, dest: tr.dest, kind: d.kind, delay: d.delay || 0, value: d.value || 0, refund: d.refund || 0, cases: (d.contracts || []).length };
      this.tripLog.push(e); if (this.tripLog.length > 40) this.tripLog.shift();
      if (d.kind === 'robbery') {
        this.toast(t('ui2.ev.robbery', { n, value: money(e.value) }), 'bad');
        this.toast(e.refund ? t('ui2.ev.refund', { value: money(e.refund) }) : t('ui2.ev.noRefund'), e.refund ? 'money' : 'bad');
        this.app.audio?.play('deny');
      } else this.toast(this.evText(e), 'info');
      this.hudT = 99;
    }
  }
  // Text einer Meldung (Logbuch, Flotte)
  evText(e) { const t = this.app.t; return e.kind === 'robbery' ? t('ui2.ev.robbery', { n: e.n, value: money(e.value) }) + (e.refund ? ' · ' + t('ui2.ev.refund', { value: money(e.refund) }) : '') : t('ui2.ev.' + e.kind, { n: e.n, name: e.dest ? t('region.' + e.dest) : '—', d: e.delay }); }

  // ---------- Sprache ----------
  applyLangDom() {
    const t = this.app.t; document.documentElement.lang = getLang();
    this.$('.h-money small').textContent = t('hud.account');
    this.$('.h-lock').textContent = t('hud.lockHint');
    this.$('.lt-help').title = t('tour.btn');
  }
  relabel() {
    this.applyLangDom(); this.cache = {}; this.hudT = 99; this.app.events?.('lang', getLang());   // 3D-Schilder (Kisten-Etiketten) neu schreiben
    if (this.mode === 'menu' || this.mode === 'pause') this.renderMenu();
    if (this.mode === 'laptop') this.renderLaptop();
  }

  // =====================================================================
  // Menü (Titel und Pause)
  // =====================================================================
  renderMenu() {
    const t = this.app.t, pause = this.mode === 'pause', side = this.$('.menu-side');
    const items = [];
    const co = this.app.coop;
    if (pause && co?.guest) {   // Koop-Gast: kein Speichern/Laden (die Welt gehört dem Host)
      items.push(['resume', t('menu.resume'), '', 'play']);
      items.push(['page:coop', t('menu.coop'), co.code, 'user']);
      items.push(['page:settings', t('menu.settings'), '', 'gear']);
      items.push(['page:manual', t('menu.manual'), '', 'book']);
      items.push(['mainmenu', t('coop.leave'), '', 'power']);
    } else if (pause) {
      items.push(['resume', t('menu.resume'), '', 'play']);
      items.push(['page:save', t('menu.save'), '', 'save']);
      items.push(['page:load', t('menu.load'), '', 'folder']);
      items.push(['page:coop', t('menu.coop'), co?.host ? co.code : '', 'user']);
      items.push(['page:settings', t('menu.settings'), '', 'gear']);
      items.push(['page:manual', t('menu.manual'), '', 'book']);
      if (this.tut.active()) items.push(['skipTut', t('tut.skip'), '', 'x']);
      items.push(['mainmenu', t('menu.mainmenu'), '', 'power']);
    } else {
      const ls = SAVE.last(), slot = ls && this.app.hasSave(ls) ? ls : this.app.hasSave('auto') ? 'auto' : null;
      if (slot) { const i = SAVE.info(slot); items.push(['continue', t('menu.continue'), `${this.slotName(slot)} · ${money(i.money)} · ${t('hud.lvlShort', { n: lvlOf(i.xp) })}`, 'play']); }
      items.push(['new', t('menu.new'), slot ? '' : t('menu.newSub'), 'crate']);
      items.push(['page:load', t('menu.load'), '', 'folder']);
      items.push(['page:coop', t('menu.coopJoin'), '', 'user']);
      items.push(['page:settings', t('menu.settings'), '', 'gear']);
      items.push(['page:manual', t('menu.manual'), '', 'book']);
    }
    side.innerHTML = `<div class="logo"><span>CRATE</span><em>&amp;</em><span>CALIBER</span></div>
      <div class="tagline">${esc(pause ? t('menu.paused') : t('menu.tagline'))}</div>
      <nav class="mnav">${items.map(([a, label, sub, icn], i) => {
        const [act, p] = a.split(':');
        return `<button class="mbtn${this.page && this.page === p ? ' on' : ''}" data-act="${act}"${p ? ` data-p="${p}"` : ''} style="--d:${i * 45}ms"><i>${String(i + 1).padStart(2, '0')}</i>${ic(icn)}<b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</button>`;
      }).join('')}</nav>
      <div class="menu-lang">${['de', 'en'].map(l => `<button class="${getLang() === l ? 'on' : ''}" data-act="lang" data-v="${l}">${l.toUpperCase()}</button>`).join('')}</div>`;
    this.$('.menu-foot').innerHTML = pause ? '' : `<span>${esc(t('menu.foot'))}</span><span>v1 · ${esc(t('menu.fiction'))}</span>`;
    this.renderPage();
  }
  setPage(p) { this.page = this.page === p ? null : p; this.renderMenu(); }
  renderPage() {
    const box = this.$('.menu-page'), t = this.app.t, p = this.page;
    box.hidden = !p; box.classList.toggle('wide', p === 'manual'); this.$('#menu').classList.toggle('paged', !!p); if (!p) { box.innerHTML = ''; return; }
    const title = { load: t('menu.load'), save: t('menu.save'), settings: t('menu.settings'), manual: t('menu.manual'), coop: t('menu.coop') }[p];
    let body = '';
    if (p === 'load' || p === 'save') body = this.pageSlots(p);
    else if (p === 'settings') body = this.pageSettings();
    else if (p === 'manual') body = this.pageManual();
    else if (p === 'coop') body = this.app.coop?.page() || '';
    box.innerHTML = `<header><h2>${esc(title)}</h2><button class="iconbtn" data-act="page" data-p="${p}" title="${esc(t('ui.close'))}">${ic('x')}</button></header><div class="pg-body pg-${p}">${body}</div>`;
    box.classList.remove('in'); void box.offsetWidth; box.classList.add('in');
  }
  pageSlots(kind) {
    const t = this.app.t, save = kind === 'save';
    const slots = save ? ['1', '2', '3', 'auto'] : SAVE.SLOTS;
    const rows = slots.map(s => {
      const i = SAVE.info(s);
      const info = i ? `<div class="slot-info"><span>${ic('cart')}${money(i.money)}</span><span>${ic('star')}${esc(t('hud.lvlShort', { n: lvlOf(i.xp) }))}</span><span>${ic('clock')}${hours(i.time)}</span><span>${ic('truck')}${i.done}</span></div>
        <div class="slot-date">${i.at ? new Date(i.at).toLocaleString(loc(), { dateStyle: 'medium', timeStyle: 'short' }) : ''}</div>` : `<div class="slot-empty">${esc(t('load.empty'))}</div>`;
      let btns = '';
      if (save) btns = `<button class="btn ${i ? 'ghost' : 'hz'}" data-act="slotSave" data-slot="${s}">${ic('save')}${esc(i ? t('load.overwrite') : t('load.save'))}</button>`;
      else if (i) btns = `<button class="btn hz" data-act="slotLoad" data-slot="${s}">${ic('play')}${esc(t('load.load'))}</button>
        <button class="iconbtn" data-act="slotExport" data-slot="${s}" title="${esc(t('load.export'))}">${ic('down')}</button>
        <button class="iconbtn red" data-act="slotDel" data-slot="${s}" title="${esc(t('load.delete'))}">${ic('trash')}</button>`;
      return `<div class="slot${i ? '' : ' free'}"><div class="slot-tag">${s === 'auto' ? 'A' : s === 'coop' ? 'K' : s}</div><div class="slot-main"><b>${esc(this.slotName(s))}</b>${info}</div><div class="slot-btns">${btns}</div></div>`;
    }).join('');
    const foot = save
      ? `<button class="btn ghost" data-act="exportCur">${ic('down')}${esc(t('load.exportCur'))}</button>`
      : `<button class="btn ghost" data-act="import">${ic('up')}${esc(t('load.import'))}</button>${this.mode === 'pause' ? `<button class="btn ghost" data-act="exportCur">${ic('down')}${esc(t('load.exportCur'))}</button>` : ''}`;
    return `<p class="pg-note">${esc(save ? t('load.saveNote') : t('load.loadNote'))}</p><div class="slots">${rows}</div><div class="pg-foot">${foot}</div>`;
  }
  setFmt(k, v) { return k === 'fov' ? Math.round(v) + '°' : k === 'sens' || k === 'padSens' ? v.toFixed(2) + '×' : Math.round(v * 100) + ' %'; }
  pageSettings() {
    const t = this.app.t, s = this.app.settings;
    const row = (k, label, min, max, step) => `<label class="set-row"><span>${esc(label)}</span><input type="range" data-set="${k}" min="${min}" max="${max}" step="${step}" value="${s[k]}" style="--p:${((s[k] - min) / (max - min) * 100).toFixed(1)}%"><output>${this.setFmt(k, +s[k])}</output></label>`;
    const seg = (act, cur, opts) => `<div class="seg">${opts.map(([v, l]) => `<button class="${cur === v ? 'on' : ''}" data-act="${act}" data-v="${v}">${esc(l)}</button>`).join('')}</div>`;
    return `<div class="set-grp"><h4>${esc(t('set.control'))}</h4>${row('sens', t('set.sens'), .2, 3, .05)}${row('fov', t('set.fov'), 60, 100, 1)}</div>
      <div class="set-grp"><h4>${esc(t('set.pad'))}</h4>${row('padSens', t('set.padSens'), .3, 2.5, .05)}
        ${[['padInvert', false], ['padRumble', true], ['padAim', true]].map(([k, d]) => `<div class="set-row"><span>${esc(t('set.' + k))}</span><div class="seg">${[[1, t('set.on')], [0, t('set.off')]].map(([v, l]) => `<button class="${+(s[k] ?? d) === v ? 'on' : ''}" data-act="padSet" data-k="${k}" data-v="${v}">${esc(l)}</button>`).join('')}</div></div>`).join('')}
        <p class="pg-note">${esc(t(PAD.on ? 'set.padOn' : 'set.padHint'))}</p></div>
      ${this.app.hints?.settingsHtml?.() || ''}
      <div class="set-grp"><h4>${esc(t('set.audio'))}</h4>${row('vol', t('set.sfx'), 0, 1, .01)}${row('music', t('set.music'), 0, 1, .01)}</div>
      <div class="set-grp"><h4>${esc(t('set.gfx'))}</h4><div class="set-row"><span>${esc(t('set.quality'))}</span>${seg('quality', s.quality, [['low', t('set.low')], ['mid', t('set.mid')], ['high', t('set.high')]])}</div>
        <p class="pg-note">${esc(t('set.qualityHint'))}</p></div>
      <div class="set-grp"><h4>${esc(t('set.fx'))}</h4>${['post', 'gi', 'rays', 'haze', 'weather', 'decals', 'grain', 'floorRefl', 'life', 'dayCycle', 'camBob', 'intro', 'hands', 'laptop3d', 'autoRes'].map(k => `<div class="set-row"><span>${esc(t('set.' + k))}${k === 'autoRes' ? ` <small class="set-res">(${esc(t('set.resNow', { p: Math.round(this.app.renderer.getPixelRatio() / devicePixelRatio * 100) }))})</small>` : ''}</span><div class="seg">${[[1, t('set.on')], [0, t('set.off')]].map(([v, l]) => `<button class="${+this.app.gfx(k) === v ? 'on' : ''}" data-act="gfx" data-k="${k}" data-v="${v}">${esc(l)}</button>`).join('')}</div></div>`).join('')}<div class="set-row"><span>${esc(t('set.aa'))}</span><div class="seg">${['taa', 'smaa', 'fxaa'].map(v => `<button class="${this.app.gfx('aa') === v ? 'on' : ''}" data-act="gfxs" data-k="aa" data-v="${v}">${v.toUpperCase()}</button>`).join('')}</div></div>
        <p class="pg-note">${esc(t('set.fxHint'))}</p></div>
      <div class="set-grp"><h4>${esc(t('set.lang'))}</h4><div class="set-row"><span>${esc(t('set.langLabel'))}</span>${seg('lang', getLang(), [['de', 'Deutsch'], ['en', 'English']])}</div></div>`;
  }
  // ---------- Handbuch (Menü › Handbuch) ----------
  // Links die Abschnitte, rechts der Inhalt (scrollt). Namen, Preise, Stufen, Rezepte kommen zur Laufzeit aus data.js – bleiben also richtig,
  // wenn sich die Daten ändern. Im Pausemenü sind Zeilen über der eigenen Ruf-Stufe gedimmt, gekaufte Ausbauten haben einen Haken.
  pageManual() {
    const t = this.app.t, sec = MAN_SECS.some(x => x[0] === this.manSec) ? this.manSec : 'keys';
    const nav = MAN_SECS.map(([id, icn]) => `<button class="${id === sec ? 'on' : ''}" data-act="manSec" data-s="${id}">${ic(icn)}<span>${esc(t('man.sec.' + id))}</span></button>`).join('');
    return `<div class="man2"><nav class="man-toc">${nav}</nav><div class="man-body man-${sec}"><h3>${esc(t('man.sec.' + sec))}</h3>${this.manSection(sec)}</div></div>`;
  }
  manSection(sec) {
    const t = this.app.t, eco = this.app.eco, live = this.mode === 'pause' && !!eco?.level;
    const lv = live ? eco.level() : 0, own = id => live && !!eco.has?.(id);
    const pct = x => Math.round(x * 100);
    const hh = h => `${Math.floor(h)}:${String(Math.round(h % 1 * 60)).padStart(2, '0')}`;
    const up = id => t('up.' + id);
    const H = k => `<h4>${esc(t(k))}</h4>`;
    const P = (k, v) => `<p class="man-p">${esc(t(k, v))}</p>`;
    const UL = ks => `<ul class="tips">${ks.map(k => `<li>${esc(Array.isArray(k) ? t(k[0], k[1]) : t(k))}</li>`).join('')}</ul>`;
    const OL = ks => `<ol class="flow">${ks.map(k => `<li>${esc(Array.isArray(k) ? t(k[0], k[1]) : t(k))}</li>`).join('')}</ol>`;
    const LV = n => `<span class="man-lv">${n}</span>`;
    const TB = (head, rows, cls = '') => `<div class="man-tw"><table class="man-tbl ${cls}"><thead><tr>${head.map(h => `<th>${esc(t(h))}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table></div>`;
    const TR = (cells, lvl = 0) => `<tr${lv && lvl > lv ? ' class="lk"' : ''}>${cells.map(c => `<td>${c}</td>`).join('')}</tr>`;
    const NM = (name, sub = '') => `<b>${esc(name)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}`;
    // Ausbauten als Tabelle: Name (+ braucht …), Kosten, Stufe, Wirkung; extra = zusätzliche Spalte [Kopf, id => Html]
    const upTable = (ids, extra) => TB(['man.th.up', 'man.th.cost', 'man.th.lvl', 'man.th.effect', ...(extra ? [extra[0]] : [])], ids.filter(id => UPGRADES[id]).map(id => {
      const U = UPGRADES[id], nd = needsOf(id);
      return TR([`<b>${esc(up(id))}</b>${own(id) ? ic('check', 'own') : ''}${nd.length ? `<small>${esc(t('man.needs', { list: nd.map(up).join(', ') }))}</small>` : ''}`,
        money(U.cost), LV(U.lvl), esc(t('upd.' + id)), ...(extra ? [extra[1](id)] : [])], U.lvl);
    }), 'm-ups');
    const good = key => t('good.' + key.replace(':', '_'));
    const buyable = k => { try { return kindOf(k).buyable; } catch (e) { return false; } };

    if (sec === 'keys') {
      const G = [['man.kg.move', [['W A S D', 'man.k.move'], ['Shift', 'man.k.run'], ['Space', 'man.k.jump'], ['C', 'man.k.c']]],
        ['man.kg.hands', [['LMB', 'man.k.lmb'], ['RMB', 'man.k.rmb'], ['E', 'man.k.e'], ['F', 'man.k.f'], ['G', 'man.k.g'], ['Q', 'man.k.q'], ['T', 'man.k.t'], ['L', 'man.k.l'], ['M', 'man.k.m'], ['V', 'man.k.v'], ['X', 'man.k.x']]],
        ['man.kg.gun', [['H', 'man.k.h'], ['R', 'man.k.r'], ['B', 'man.k.b'], ['K', 'man.k.k'], ['N', 'man.k.n']]],
        ['man.kg.ui', [['Tab', 'man.k.tab'], ['Esc', 'man.k.esc']]]];
      const pr = padManualRows(), ptab = rows => `<table class="keys pad-keys">${rows.map(([g, d]) => `<tr><td>${g}</td><td>${esc(t(d))}</td></tr>`).join('')}</table>`;
      return G.map(([g, keys]) => `${H(g)}<table class="keys">${keys.map(([k, d]) => `<tr><td>${k.split(' ').map(kcap).join('')}</td><td>${esc(t(d))}</td></tr>`).join('')}</table>`).join('')
        + H('man.kg.pad') + P('pad.note') + ptab(pr.play) + H('man.kg.padUi') + ptab(pr.ui);   // Controller (gamepad.js)
    }
    if (sec === 'flow') return P('man.flowIntro') + OL(['man.s1', 'man.s2', 'man.s3', 'man.s4', 'man.s5', 'man.s6', 'man.s7']) + P('man.flowMore');
    if (sec === 'order') {
      const cnt = c => ALL_KEYS.filter(k => k[0] === c && buyable(k)).length;
      const cats = ['w', 'k', 'm', 'a', 'g', 'v', 'c'].map(c => `${t('lt.cat.' + c)} (${cnt(c)})`).join(' · ');
      const bulk = [...BULK].sort((x, y) => x.min - y.min).map(b => t('ui2.shop.from', { n: b.min, p: pct(b.off) })).join(', ');
      const src = [
        ['man.src.wholesale', esc(cats), t('man.src.wholesale.h', { d: DELIVERY_DELAY[0], x: DELIVERY_DELAY[1], ex: up('express') })],
        ['man.src.bulk', esc(t('man.src.bulk.w', { n: BIG.min })), t('man.src.bulk.h', { list: bulk })],
        ['man.src.shadow', esc(t('man.src.shadow.w', { n: INGREDIENT_IDS.length })), t('man.src.shadow.h', { a: up('z_lab'), l: UPGRADES.z_lab.lvl, b: up('z_lab2') })],
        ['man.src.black', esc(t('man.src.black.w')), t('man.src.black.h')],
        ['man.src.reorder', esc(t('man.src.reorder.w')), t('man.src.reorder.h', { a: up('sw_reorder'), c: money(UPGRADES.sw_reorder.cost), l: UPGRADES.sw_reorder.lvl })],
        ['man.src.up', esc(t('man.src.up.w')), t('man.src.up.h')],
        ['man.src.staff', esc(STAFF_IDS.map(r => t('staff.role.' + r)).join(', ')), t('man.src.staff.h')],
        ['man.src.lab', esc(t('man.src.lab.w')), t('man.src.lab.h')],
        ['man.src.start', esc(t('man.src.start.w')), t('man.src.start.h')],
      ].map(([k, w, h]) => TR([`<b>${esc(t(k))}</b>`, w, esc(h)]));
      // Freischaltung je Stufe: neue Ware im Großhandel (Bausätze zusammen mit der Waffe) und neue Ausbauten
      const groups = [['w', 'man.o.wk'], ['m', 'lt.cat.m'], ['a', 'lt.cat.a'], ['g', 'lt.cat.g'], ['v', 'lt.cat.v'], ['c', 'lt.cat.c'], ['i', 'lt.cat.i']];
      const lvRows = LEVELS.map((rep, i) => {
        const l = i + 1, keys = ALL_KEYS.filter(k => buyable(k) && kindOf(k).lvl === l);
        const goods = groups.map(([c, lab]) => { const ks = keys.filter(k => k[0] === c); return ks.length ? `<div><em>${esc(t(lab))}:</em> ${esc(ks.map(k => this.itemTitle(k)).join(', '))}</div>` : ''; }).join('');
        const ups = UPGRADE_IDS.filter(id => UPGRADES[id].lvl === l).map(up);
        if (!goods && !ups.length) return '';
        return TR([LV(l), rep.toLocaleString(loc()), goods || '—', ups.length ? `<small class="man-ups">${esc(ups.join(', '))}</small>` : '—'], l);
      }).filter(Boolean);
      return P('man.o.intro') + H('man.o.src') + TB(['man.th.src', 'man.th.what', 'man.th.how'], src, 'm-src')
        + H('man.o.lv') + P('man.o.lvNote') + TB(['man.th.lvl', 'man.th.rep', 'man.th.new', 'man.th.ups'], lvRows, 'm-lv');
    }
    if (sec === 'bench') {
      const guns = [...WEAPON_IDS].sort((a, b) => CLASSES.indexOf(WEAPONS[a].cls) - CLASSES.indexOf(WEAPONS[b].cls) || WEAPONS[a].lvl - WEAPONS[b].lvl)
        .map(w => { const W = WEAPONS[w]; return TR([NM(W.name), esc(t('cls.' + W.cls)), esc(AMMO[W.ammo].name), LV(W.lvl), money(W.buy), money(W.kit)], W.lvl); });
      const mods = [...MOD_IDS].sort((a, b) => ['optic', 'muzzle', 'under', 'side', 'mag'].indexOf(MODS[a].slot) - ['optic', 'muzzle', 'under', 'side', 'mag'].indexOf(MODS[b].slot) || MODS[a].lvl - MODS[b].lvl)
        .map(m => { const M = MODS[m]; return TR([NM(t('mod.' + m)), esc(t('mslot.' + modSlotLabel(m))), esc(M.fits.map(c => t('man.cls.' + c)).join(', ')), LV(M.lvl), money(M.buy)], M.lvl); });
      return P('man.b.intro') + UL(['man.b.1', 'man.b.2', 'man.b.3', 'man.b.4', ['man.b.5', { a: money(EMPTIES.tray.deposit), b: money(EMPTIES.tray_long.deposit) }], 'man.b.6'])
        + H('man.b.ups') + upTable(['bench2', 'driver', 'air', 'modjig', 'directpack', 'assembler', 'modbot', 'range'])
        + H('man.b.guns') + TB(['man.th.gun', 'man.th.cls', 'man.th.ammo', 'man.th.lvl', 'man.th.buy', 'man.th.kit'], guns)
        + H('man.b.mods') + P('man.b.modsNote') + TB(['man.th.mod', 'man.th.slot', 'man.th.fits', 'man.th.lvl', 'man.th.price'], mods);
    }
    if (sec === 'lab') {
      const prime = pct(WARES.haze_p.sell / WARES.haze.sell - 1);
      const stUp = st => st === 'growbox' ? 'growbox1' : st;
      // je Sorte: Station mit Zutaten, die das Zwischenprodukt liefert (Trockengestell nur als Zwischenschritt), dann Packtisch
      const prods = BATCH_IDS.map(id => {
        const st = LAB_STATIONS.find(s => LAB_RECIPES[s].out === 'b:' + id && Object.keys(LAB_RECIPES[s].in).length); if (!st) return '';
        const r = LAB_RECIPES[st], ins = Object.entries(r.in).map(([k, n]) => (n > 1 ? n + '× ' : '') + good(k)).join(' + ');
        const chain = `${ins} → ${t('lab.st.' + st)}${r.via ? ' → ' + t('lab.st.' + r.via) : ''} = ${r.yield || 1}× ${good('b:' + id)}`;
        const pack = `+ ${good('i:bags')} → ${t('lab.st.packtable')} = ${LAB_YIELD}× ${good('d:' + id)}`;
        const u = stUp(st), ups = [...new Set([u, ...needsOf(u), ...(r.via ? [r.via] : []), 'packtable'])].filter(x => x !== 'z_lab' && UPGRADES[x]);
        const lvl = Math.max(WARES[id].lvl, ...ups.map(x => UPGRADES[x].lvl));
        return TR([NM(good('d:' + id)), `${esc(chain)}<small>${esc(pack)}</small>`, esc(ups.map(up).join(', ')), `${money(WARES[id].sell)}<small>${esc(t('man.l.prime'))} ${money(WARES[id + '_p'].sell)}</small>`], lvl);
      });
      const labUps = UPGRADE_IDS.filter(id => UPGRADES[id].cat === 'lab');
      const heatOf = id => { const h = HEAT.lab[id.replace(/\d+$/, '')]; return h ? `+${String(h).replace('.', getLang() === 'de' ? ',' : '.')}` : '—'; };
      const ings = INGREDIENT_IDS.map(id => { const I = INGREDIENTS[id], key = 'i:' + id, st = this.labUse(key);
        return TR([NM(good(key)), money(I.buy), esc(st.map(x => t('lab.st.' + x)).join(', ') || '—'), `${LV(I.lvl)} <small>${esc(up(I.need || 'z_lab'))}</small>`], I.lvl); });
      return P('man.l.intro', { lab: up('z_lab'), c: money(UPGRADES.z_lab.cost), l: UPGRADES.z_lab.lvl, h2: up('hall2'), lab2: up('z_lab2') })
        + H('man.l.how') + OL(['man.l.1', 'man.l.2', ['man.l.3', { n: LAB_YIELD, m: LAB_YIELD + LAB_HELP.vacuumYield, vac: up('vacuum') }],
          ['man.l.4', { q: pct(PRIME_Q), a: pct(LAB_HELP.primeQ), p: prime, an: up('analyzer') }], ['man.l.5', { c1: t('client.velvet'), c2: t('client.ironsaints') }]])
        + H('man.l.prod') + TB(['man.th.ware', 'man.th.recipe', 'man.th.ups', 'man.th.sell'], prods, 'm-prod')
        + P('man.l.cut', { mixer: t('lab.st.mixer'), filler: good('i:filler'), q: pct(CUT_Q) })
        + H('man.l.care') + UL(['man.l.k1', 'man.l.k2', 'man.l.k3', 'man.l.k4'])
        + H('man.l.st') + upTable(labUps, ['man.th.heat', heatOf])
        + H('man.l.ing') + TB(['man.th.ing', 'man.th.price', 'man.th.for', 'man.th.from'], ings)
        + H('man.l.risk') + UL(['man.l.r1', ['man.l.r2', { role: t('staff.role.chemist'), q: pct(LAB_HELP.chemistQ) }], 'man.l.r3']);
    }
    if (sec === 'shop') {
      return H('man.sh.shop') + P('man.sh.intro', { up: up('shop'), c: money(UPGRADES.shop.cost), l: UPGRADES.shop.lvl })
        + UL(['man.sh.1', ['man.sh.2', { a: pct(SHOP.priceMin), b: pct(SHOP.priceMax) }], ['man.sh.3', { n: SHOP.drugWeight }], ['man.sh.4', { role: t('staff.role.clerk') }]])
        + upTable(['shop_neon', 'shop_case', 'shop_cam', 'shop_uv'])
        + H('man.sh.heat') + UL([['man.sh.h1', { max: HEAT.max, d: HEAT.sell.d, w: HEAT.sell.w, c: HEAT.contract, dec: HEAT.decay }],
          ['man.sh.h2', { warn: HEAT.warn, raid: HEAT.raid, fine: pct(HEAT.fine), law: up('lawyer') }],
          ['man.sh.h3', { b: money(HEAT.bribe.base), p: pct(HEAT.bribe.pct), drop: HEAT.bribe.drop }], 'man.sh.h4'])
        + H('man.sh.ev') + UL(['man.sh.e1', 'man.sh.e2', ['man.sh.e3', { uv: up('shop_uv') }], 'man.sh.e4', 'man.sh.e5', 'man.sh.e6']);
    }
    if (sec === 'storage') {
      const regs = [...REGION_IDS].sort((a, b) => REGIONS[a].dist - REGIONS[b].dist).map(r => { const R = REGIONS[r], cl = CLIENT_IDS.filter(c => CLIENTS[c].regions.includes(r));
        return TR([NM(t('region.' + r)), `${R.dist}\u00a0s`, R.bonus ? `+${pct(R.bonus)}\u00a0%` : '—', esc(cl.map(c => t('client.' + c)).join(', '))]); });
      const ev = k => TRUCK_EVENTS.find(e => e.kind === k) || { p: 0, delay: 0 };
      return H('man.st.goods') + UL(['man.st.g1', 'man.st.g2', 'man.st.g3', ['man.st.g4', { a: money(EMPTIES.tray.deposit), b: money(EMPTIES.tray_long.deposit) }],
          ['man.st.g5', { p: pct(SCRAP_RATE) }], ['man.st.g6', { a: HAND_CAP[0], b: HAND_CAP[HAND_CAP.length - 1] }]])
        + upTable(['carry1', 'carry2', 'carry3', 'cart', 'jack', 'forklift', 'cratestore'])
        + H('man.st.logi') + UL(['man.st.l1', 'man.st.l2', 'man.st.l3', 'man.st.l4', 'man.st.l5', ['man.st.l6', { up: up('directpack'), sw: up('sw_reorder') }]])   // Logistik-Hilfen (logistics.js)
        + H('man.st.ship') + UL([['man.st.s1', { big: up('bigtruck'), heavy: up('heavytruck') }], 'man.st.s2',
          ['man.st.s3', { c: pct(ev('customs').p), cd: ev('customs').delay, b: pct(ev('breakdown').p), bd: ev('breakdown').delay, r: pct(ev('robbery').p) }],
          ['man.st.s4', { p: pct(INSURE_PREMIUM), r: pct(INSURE_REFUND), ins: up('insurance'), arm: up('armor') }]])
        + TB(['man.th.region', 'man.th.trip', 'man.th.bonus', 'man.th.clients'], regs)
        + upTable(['truck2', 'truck3', 'bigtruck', 'heavytruck', 'turbo', 'armor', 'insurance', 'loader', 'sw_dispatch']);
    }
    if (sec === 'staff') {
      const rows = STAFF_IDS.map(r => { const S = STAFF[r]; return TR([NM(t('staff.role.' + r)), money(S.hire), money(S.wage), LV(S.lvl), S.need ? esc(up(S.need)) : '—', esc(t('ui2.stf.d.' + r))], S.lvl); });
      return P('man.p.intro') + TB(['man.th.role', 'man.th.hire', 'man.th.wage', 'man.th.lvl', 'man.th.need', 'man.th.task'], rows, 'm-staff')
        + UL(['man.p.1', ['man.p.2', { role: t('staff.role.fitter'), opt: t('ui2.stf.ordersOnly') }], 'man.p.3', 'man.p.4']);
    }
    if (sec === 'defense') {
      const B = BURGLARY;
      const mags = MAG_IDS.map(id => { const M = MAGS[id], ws = WEAPON_IDS.filter(w => MAG_OF[w] === id).map(w => WEAPONS[w].name);
        return TR([NM(t('mag.' + id)), esc(AMMO[M.cal].name), String(M.cap), esc(ws.join(', ')), LV(M.lvl), money(M.buy)], M.lvl); });
      const ammo = AMMO_IDS.map(id => { const A = AMMO[id], ws = WEAPON_IDS.filter(w => WEAPONS[w].ammo === id).map(w => WEAPONS[w].name);
        return TR([NM(t('ammo', { name: A.name })), String(AMMO_BOX[id] || '—'), esc(ws.join(', ')), LV(A.lvl), money(A.buy)], A.lvl); });
      const vests = VEST_IDS.map(id => { const V = VESTS[id]; return TR([NM(t('vest.' + id)), String(V.ap), `${pct(V.absorb)}\u00a0%`, V.slow < 1 ? `−${pct(1 - V.slow)}\u00a0%` : '—', LV(V.lvl), money(V.buy)], V.lvl); });
      const tube = Object.entries(TUBE).map(([w, n]) => `${WEAPONS[w].name} (${n})`).join(', ');
      return P('man.d.intro') + UL(['man.d.1', 'man.d.2', 'man.d.3', 'man.d.4', 'man.d.5', ['man.d.6', { hp: PLAYER_HP.hp, s: PLAYER_HP.regenDelay }],
          ['man.d.7', { from: hh(B.from), to: hh(B.to), l: B.minLvl, a: B.n[0], b: B.n[1] }], 'man.d.8', 'man.d.9'])
        + H('man.d.sec') + upTable(UPGRADE_IDS.filter(id => UPGRADES[id].cat === 'sec'))
        + H('man.d.mags') + TB(['man.th.mag', 'man.th.cal', 'man.th.cap', 'man.th.guns', 'man.th.lvl', 'man.th.price'], mags) + P('man.d.tube', { list: tube })
        + H('man.d.ammo') + TB(['man.th.ammo', 'man.th.box', 'man.th.guns', 'man.th.lvl', 'man.th.price'], ammo)
        + H('man.d.vests') + TB(['man.th.vest', 'man.th.ap', 'man.th.absorb', 'man.th.slow', 'man.th.lvl', 'man.th.price'], vests);
    }
    if (sec === 'vault') return H('man.v.armory') + UL(['man.v.1', 'man.v.2', 'man.v.3', 'man.v.4', 'man.v.5', 'man.v.6'])
      + H('man.v.lab') + UL(['man.v.l1', 'man.v.l2', 'man.v.l3']);
    if (sec === 'break') {   // Konsumgüter, Pausenecke, Dart (consume.js, CONSUME.md)
      const goods = Object.entries(CONSUME).map(([id, x]) => TR([NM(t('cons.name.' + id)), esc(x.from === 'delivery' ? t('cons.tab.food') : t('cons.st.' + x.from)),
        x.from === 'delivery' ? money(x.buy + DELIVERY.fee) : x.buy ? money(x.buy) : esc(t('man.b.free')), esc(t('cons.eff.' + x.buff))]));
      const refills = Object.entries(REFILL).map(([id, r]) => TR([NM(t('cons.refillName', { name: t('cons.st.' + r.at) })), money(r.buy), LV(r.lvl)], r.lvl));
      return H('man.b.how') + UL(['man.b.1', 'man.b.2', 'man.b.3', 'man.b.4'])
        + H('man.b.goods') + TB(['man.th.good', 'man.th.from', 'man.th.price', 'man.th.effect'], goods)
        + H('man.b.refill') + P('man.b.refillP') + TB(['man.th.good', 'man.th.price', 'man.th.lvl'], refills)
        + H('man.b.dart') + UL(['man.b.d1', 'man.b.d2', 'man.b.d3', 'man.b.d4'])
        + H('man.b.ups') + upTable(['breakroom', 'humidor']);
    }
    if (sec === 'style') return H('man.s.paint') + UL(['man.s.p1', 'man.s.p2', 'man.s.p3']) + H('man.s.brand') + UL(['man.s.b1', 'man.s.b2'])
      + H('man.s.decor') + UL(['man.s.d1', 'man.s.d2', 'man.s.d3', 'man.s.d4']);
    return UL(['man.t1', 'man.t2', 'man.t3', 'man.t4', 'man.t5', 'man.t6', 'man.t7', 'man.t8', 'man.t9', 'man.t10']);
  }

  // =====================================================================
  // HUD
  // =====================================================================
  updateHud(dt) {
    const a = this.app, t = a.t, eco = a.eco, I = a.interact; if (!eco || !I) return;
    // Geld (zählt hoch/runter, Puls bei Änderung)
    const m = eco.S.money;
    if (this.moneyTarget === null) { this.moneyTarget = m; this.moneyShown = m; }
    if (m !== this.moneyTarget) {
      const d = m - this.moneyTarget; this.moneyTarget = m;
      const box = this.$('.h-money'); box.classList.remove('up', 'down'); void box.offsetWidth; box.classList.add(d > 0 ? 'up' : 'down');
      const em = $(box, 'em'); em.textContent = signed(d); em.className = d > 0 ? 'pos' : 'neg'; void em.offsetWidth; em.classList.add('show');
    }
    this.moneyShown += (m - this.moneyShown) * Math.min(1, dt * 5); if (Math.abs(m - this.moneyShown) < .5) this.moneyShown = m;
    this.setText('.h-money b', money(this.moneyShown));
    // Ruf
    const L = eco.levelInfo();
    this.setText('.h-lvl', String(L.lvl));
    this.setText('.h-rep small', L.need ? `${t('hud.rep')} · ${Math.floor(L.cur)} / ${L.need}` : `${t('hud.rep')} · ${t('hud.max')}`);
    this.$('.h-bar i').style.width = (L.frac * 100).toFixed(1) + '%';
    // Lohn je Minute + Streik-Warnung (unter dem Ruf)
    const wpm = eco.wagePerMin(), wg = this.$('.h-wage'), fix = ((eco.rentPerHour?.() || 0) + (eco.powerPerHour?.() || 0)) / 60;   // je Minute wie der Lohn (Kosten gelten je 3 600 s Spielzeit, nicht je Uhr-Stunde: die dauert 50 s)
    wg.hidden = !(wpm > 0 || fix > 0);
    if (wpm > 0 || fix > 0) this.setHtml('.h-wage span', (wpm > 0 ? `${ic('user')}${esc(t('ui2.hud.wage', { n: money(wpm) }))}` : '') + (fix > 0 ? `${ic('bolt')}${esc(t('lu.hud.costs', { n: money(fix) }))}` : ''));
    this.hudHeat(dt);
    const strike = !!eco.S.strike && eco.staffCount() > 0, sk = this.$('.h-strike');
    sk.hidden = !strike;
    if (strike) this.setHtml('.h-strike', `${ic('warn')}<div><b>${esc(t('ui2.hud.strike'))}</b><span>${esc(t('ui2.hud.strikeWhy'))}</span></div>`);
    // Fokus der Auftragskarte: angezielte Auftragskiste
    const fC = I.tCase?.(); if (fC && fC.cid !== this.focusCid) { this.focusCid = fC.cid; this.hudT = 1; }
    // Fadenkreuz + Hinweis
    const P = I.prompt(), has = !!(P.title || P.keys.length > 0);
    const cr = this.$('.cross'); cr.classList.toggle('on', !!I.target && has); cr.classList.toggle('grab', P.keys.some(k => k[0] === 'LMB'));
    let html = '';
    if (P.title || P.keys.length) {
      html = `<div class="pr">${P.title ? `<div class="pr-t">${esc(P.title)}</div>` : ''}${P.sub ? `<div class="pr-s">${esc(P.sub)}</div>` : ''}`
        + (P.list?.length ? `<ul class="pr-l">${P.list.slice(0, 8).map(x => `<li class="${x.startsWith('✕') ? 'bad' : ''}">${esc(x.replace(/^✕ /, ''))}</li>`).join('')}${P.list.length > 8 ? `<li class="more">+${P.list.length - 8}</li>` : ''}</ul>` : '')
        + (P.keys.length ? `<div class="pr-k">${P.keys.map(([k, x]) => `<span>${cap(k)}<em>${esc(x)}</em></span>`).join('')}</div>` : '') + '</div>';
    }
    this.setHtml('.h-prompt', html); this.$('.h-prompt')?.classList.toggle('low', !!P.low);   // low: Waffe im Anschlag → Tafel unten
    // Hand
    const hand = I.hand, cap0 = eco.handCap(), w = Math.round(I.handWeight() * 10) / 10;   // Einzelteile wiegen Bruchteile
    let hh;
    if (I.carry) { const c = eco.contract(I.carry.cid); hh = `<div class="hd-n">${ic('crate')}<b>${esc(t('hud.case', { n: String(I.carry.cid).padStart(3, '0') }))}</b></div><div class="hd-s">${esc(c ? t('client.' + c.client) : '')}</div>`; }
    else if (a.tote?.carry) hh = `<div class="hd-n">${ic('crate')}<b>${esc(t('tote.carry'))}</b></div><div class="hd-s">${esc(t('tote.n', { n: a.tote.carry.load.length }))}</div>`;
    else if (hand.length) {   // ein Stapel zwischen den Händen; gleiche Ware mit verschiedenen Mods: Grundname + „gemischte Mods“
      const mixed = hand.some(x => kindId(x.key, x.mods) !== kindId(hand[0].key, hand[0].mods));
      hh = `<div class="hd-n"><span class="hd-c">${hand.length}×</span><b>${esc(mixed ? itemName(t, { key: hand[0].key, mods: [] }) + ' ' + t('hud.mixedMods') : itemName(t, hand[0]))}</b></div>`;
      const g = I.gatherHud?.();   // LMB gehalten: Sammel-Zähler „3 / 8“
      if (g) hh += `<div class="hd-gat${g.n >= g.max ? ' full' : ''}"><em>${esc(t('hud.gather'))}</em><b>${g.n} / ${g.max}</b></div>`;
    }
    else hh = `<div class="hd-n dim"><b>${esc(t('hud.handEmpty'))}</b></div>`;
    { const c = a.vault?.carried?.() || 0; if (c > 0) hh = (I.carry || a.tote?.carry || hand.length ? hh : '') + `<div class="hd-n"><b>${esc(t('hud.cash', { n: Math.round(c).toLocaleString('en-US') }))}</b></div>`; }   // getragenes Bargeld (vault.js)
    hh += `<div class="hd-cap" title="${esc(t('hud.handCap'))}">${Array.from({ length: cap0 }, (_, i) => `<i class="${i < w ? 'f' : ''}"></i>`).join('')}<span>${w}/${cap0}</span></div>`;
    this.setHtml('.h-hand', hh);
    this.$('.h-hand').classList.toggle('idle', !(I.handCount ? I.handCount() : hand.length) && !I.carry && !(a.vault?.carried?.() > 0));
    // Hinweis „klicken“ ohne Maussperre
    this.$('.h-lock').hidden = this.locked || this.hideLockHint || !this.lockedOnce;
    // Ziel des Tutorials
    this.renderObjective();
    // Seitenliste (seltener)
    this.hudT += dt; if (this.hudT > .3) { this.hudT = 0; this.renderSide(); }
  }
  // lab-ui: Uhrzeit (eco.hour) + Hitze-Leiste (Farbe, Puls ab 70, rot ab 90) + Razzia-Banner
  hudHeat(dt) {
    const a = this.app, t = a.t, eco = a.eco;
    const h = eco.hour ? eco.hour() : 12, hh = Math.floor(h), mm = Math.floor((h - hh) * 6) * 10;
    this.setHtml('.h-clock', `${ic('clock')}<b>${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}</b>`);
    const heat = eco.heat ? eco.heat() : 0, box = this.$('.h-heat');
    const show = heat > .5 || eco.has('z_lab') || eco.has('shop');
    box.hidden = !show;
    if (show) {
      const v = Math.round(heat), cls = heat >= HEAT.raid ? 'crit' : heat >= HEAT.warn ? 'hot' : heat >= 40 ? 'warm' : '';
      if (this.cache.heatCls !== cls) { this.cache.heatCls = cls; box.classList.remove('warm', 'hot', 'crit'); if (cls) box.classList.add(cls); }
      this.setText('.h-heat small', t('lu.hud.heat')); this.setText('.h-heat b', String(v));
      if (!this.cache.heatIc) { this.cache.heatIc = 1; this.$('.hh-ic').innerHTML = ic('flame'); }
      const i = this.$('.hh-bar i'); i.style.width = Math.min(100, heat / HEAT.max * 100).toFixed(1) + '%';
      const us = this.el.querySelectorAll('.hh-bar u'); if (us.length === 2 && !us[0].style.left) { us[0].style.left = HEAT.warn + '%'; us[1].style.left = HEAT.raid + '%'; }
    }
    this.sampleHeat();
    if (this.raidT > 0) { this.raidT -= dt; if (this.raidT <= 0) { const r = this.$('.h-raid'); r.classList.add('out'); setTimeout(() => { if (this.raidT <= 0) { r.hidden = true; r.classList.remove('out'); } }, 500); } }
  }
  // Hitze-Verlauf: alle 5 s Spielzeit ein Wert (max. 10 Spielminuten)
  sampleHeat(force = false) {
    const eco = this.app.eco; if (!eco?.heat) return;
    const H = this.heatHist, now = eco.S.time, last = H[H.length - 1];
    if (last && now < last.t - 1) H.length = 0;               // Zeit zurück (anderer Stand) → neu beginnen
    if (!force && last && now - last.t < 5) return;
    H.push({ t: now, v: eco.heat() }); while (H.length && H[0].t < now - 600) H.shift();
  }
  setText(sel, s) { if (this.cache[sel] !== s) { this.cache[sel] = s; this.$(sel).textContent = s; } }
  setHtml(sel, s) { s = padText(s); if (this.cache[sel] !== s) { this.cache[sel] = s; this.$(sel).innerHTML = s; } }   // Controller: Tastennamen → Symbole (gamepad.js)
  renderObjective() {
    const v = this.tut.view(), box = this.$('.h-obj');
    if (!v) { box.hidden = true; this.cache['.h-obj'] = ''; return; }
    box.hidden = false;
    const html = padText(`<div class="ob-h"><span>${esc(this.app.t('tut.head'))}</span><span>${v.i + 1} / ${v.n}</span></div><div class="ob-t">${esc(v.title)}</div>`
      + (v.hint ? `<div class="ob-s">${esc(v.hint)}</div>` : '') + (v.sub ? `<div class="ob-x">${esc(v.sub)}</div>` : '')
      + `<div class="ob-p">${Array.from({ length: v.n }, (_, i) => `<i class="${i < v.i ? 'd' : i === v.i ? 'c' : ''}"></i>`).join('')}</div>`);   // Controller: Tastennamen → Symbole
    if (this.cache['.h-obj'] !== html) {
      const stepChanged = this.cache.objStep !== v.i; this.cache.objStep = v.i;
      this.cache['.h-obj'] = html; box.innerHTML = html;
      if (stepChanged) { box.classList.remove('new'); void box.offsetWidth; box.classList.add('new'); }
    }
  }
  // Auftragskarte oben rechts: Fokus = Kiste, die man ansieht/zuletzt bearbeitet hat, sonst der älteste offene Auftrag.
  // Zeile abgehakt, sobald die Ware IN der Kiste liegt (cases.itemsIn + eco.remaining); Falsches/Überzähliges rot.
  focusContract() {
    const eco = this.app.eco, f = this.focusCid != null ? eco.contract(this.focusCid) : null;
    if (f && (f.status === 'open' || f.status === 'sealed')) return f;
    const open = eco.contracts().filter(c => c.status === 'open'), C = this.app.coop;
    if (C?.active && open.length) { const me = C.meName(); return open.find(c => c.who === me) || open.find(c => !c.who) || open[0]; }   // Koop: eigene Aufträge zuerst, dann freie
    return open[0] || null;
  }
  // Koop: wer macht den Auftrag? Knöpfe je Spieler (Klick = zuweisen, nochmal = freigeben)
  whoHtml(c, can) {
    const C = this.app.coop, t = this.app.t; if (!C?.active || !can) return '';
    const chips = C.list().map(p => `<button class="who${c.who === p.name ? ' on' : ''}" data-act="assign" data-id="${c.id}" data-who="${esc(p.name)}" style="--c:${C.colorOf(p.name)}"><i></i>${esc(p.me ? t('as.me') : p.name)}</button>`).join('');
    const gone = c.who && !C.list().some(p => p.name === c.who) ? `<button class="who on" data-act="assign" data-id="${c.id}" data-who="${esc(c.who)}" style="--c:#7d838a"><i></i>${esc(c.who)}</button>` : '';
    return `<div class="ac-who"><small>${esc(t(c.who ? 'as.by' : 'as.all'))}</small>${chips}${gone}</div>`;
  }
  renderCard(c) {
    const a = this.app, t = a.t, C = a.cases.ofContract(c.id), sealed = c.status !== 'open';
    const s = C && !sealed ? a.cases.status(C) : null, now = performance.now(), J = (this.ocJust ||= new Map());
    let all = 0, have = 0;
    const lis = c.lines.map((l, i) => {
      const left = sealed ? 0 : s ? (s.rem.find(r => r.key === l.key && kindId(r.key, r.mods) === kindId(l.key, l.mods))?.qty || 0) : l.qty, n = l.qty - left, ok = left === 0, id = c.id + ':' + i;
      all += l.qty; have += n;
      if (ok && !J.has(id)) J.set(id, this.ocInit ? now : 0); if (!ok) J.delete(id);
      const just = ok && now - (J.get(id) || 0) < 1300, img = a.icons?.get(kindId(l.key, l.mods || []));
      // Aufsätze einzeln unter dem Namen (vorher hinter dem Namen in einer Zeile – abgeschnitten, man sah nicht, wie viele)
      const ms = l.mods || [], k = kindOf(l.key), nm = ms.length ? (k.t === 'w' ? WEAPONS[k.id].name : itemName(t, { key: l.key, mods: [] })) : lineName(t, l);
      const mods = ms.length ? `<small class="oc-m">${ms.map(m => `<u>+ ${esc(t('mod.' + m))}</u>`).join('')}</small>` : '';
      return `<li class="${ok ? 'ok' : n ? 'part' : ''}${just ? ' just' : ''}${ms.length ? ' mods' : ''}">${img ? `<img src="${img}" alt="">` : '<i></i>'}<span>${esc(nm)}${mods}</span><em>${n}/${l.qty}</em></li>`;
    });
    const ex = new Map(); for (const e of s?.extra || []) { const k = kindId(e.key, e.mods); ex.set(k, { e, n: (ex.get(k)?.n || 0) + 1 }); }
    for (const [k, { e, n }] of ex) { const img = a.icons?.get(k); lis.push(`<li class="bad">${img ? `<img src="${img}" alt="">` : '<i></i>'}<span>${esc(lineName(t, e))}</span><em>✕ ${n}</em></li>`); }
    const foot = sealed ? `<div class="oc-f seal">${ic('truck')}${esc(t('oc.sealed'))}</div>`
      : s?.done ? `<div class="oc-f go">${esc(t('oc.close'))} ${cap('E')}</div>`
      : ex.size ? `<div class="oc-f bad">${esc(t('oc.extra'))}</div>` : !C ? `<div class="oc-f">${esc(t('oc.noCase'))}</div>` : '';
    const who = c.who && a.coop?.active ? `<div class="oc-who" style="--c:${a.coop.colorOf(c.who)}"><i></i>${esc(c.who === a.coop.meName() ? t('as.mine') : t('as.for', { name: c.who }))}</div>` : '';
    return `<div class="oc${s?.done ? ' ready' : ''}${sealed ? ' sealed' : ''}"><div class="oc-h"><b>${cid3(c.id)}</b><span>${esc(t('client.' + c.client))}</span><em>${money(c.pay)}</em></div>${who}`
      + `<div class="oc-p"><i style="width:${all ? (have / all * 100).toFixed(0) : 0}%"></i></div><ul class="oc-l">${lis.join('')}</ul>${foot}</div>`;
  }
  // Rechte Spalte: Auftragskarte, weitere Aufträge, Lkw, Lieferungen, Personal
  renderSide() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, rows = [];
    // alle aktiven (offenen) Aufträge als Karte, der fokussierte zuerst; versiegelte/weitere kompakt darunter
    const fc = this.focusContract(), open = eco.contracts().filter(c => c.status === 'open' && c !== fc), full = (fc ? [fc] : []).concat(open).slice(0, OC_MAX);
    const card = full.map(c => this.renderCard(c)).join(''); this.ocInit = true;
    for (const c of eco.contracts()) {
      if (full.includes(c)) continue;
      let st = t('status.' + c.status), cls = c.status;
      if (c.status === 'open') {
        const C = a.cases.ofContract(c.id);
        if (C) { const s = a.cases.status(C), n = s.rem.reduce((x, r) => x + r.qty, 0); st = s.done ? t('hud.sReady') : s.extra.length ? t('hud.sExtra') : t('hud.sMissing', { n }); cls = s.done ? 'ready' : 'open'; }
      }
      rows.push(`<div class="sc ${cls}"><b>${cid3(c.id)}</b><span>${esc(t('client.' + c.client))}</span><em>${esc(st)}</em></div>`);
    }
    const trucks = S.trucks.filter(x => x.status !== 'dock').map(x => {
      const ph = eco.truckPhase(x), back = x.status === 'back', E = eco.eta(x), rem = (back ? E.back : E.arrive) - S.time;
      const where = ph.hold ? `${ic(HOLD_IC[ph.hold] || 'clock')}${esc(t('ui2.fl.hold.' + (HOLD_IC[ph.hold] ? ph.hold : 'hold')))}` : esc(back ? t('hud.tBack') : t('region.' + x.dest));
      return `<div class="sc truck${ph.hold ? ' hold' : ''}"><b>${ic('truck')}${x.id + 1}</b><span>${where}</span><em>${clock(rem)}</em><i style="width:${(ph.phase === 'away' ? ph.p : back ? 1 : 0) * 100}%"></i></div>`;
    });
    // Personal: wer gerade was tut
    const crew = this.crew().map(w => `<div class="sc staff ${w.st}"><b style="--c:${w.col}">${this.portrait(w.role, 'mini')}</b><span>${esc(w.name)} · ${esc(w.st === 'strike' ? t('staff.role.' + w.role) : w.task)}</span><em>${esc(t('ui2.stf.st.' + w.st))}</em></div>`);
    const ords = S.orders.map(o => `<div class="sc order"><b>${ic('crate')}</b><span>${esc(t('hud.delivery'))}</span><em>${clock(o.at - S.time)}</em></div>`);
    const q = a.stations.chuteQueue.length;
    if (q) ords.push(`<div class="sc chute"><b>${ic('down')}</b><span>${esc(t(a.stations.padFull ? 'hud.padFull' : 'hud.inChute'))}</span><em>${q}</em></div>`);
    let html = '';
    if (card) html += `<h5>${esc(t(full.length > 1 ? 'oc.active' : 'oc.head'))}</h5>${card}`;
    if (rows.length) html += `<h5>${esc(t(card ? 'oc.more' : 'hud.contracts'))}</h5>${rows.join('')}`;
    if (trucks.length) html += `<h5>${esc(t('hud.trucks'))}</h5>${trucks.join('')}`;
    if (ords.length) html += `<h5>${esc(t('hud.deliveries'))}</h5>${ords.join('')}`;
    if (crew.length) html += `<h5>${esc(t('ui2.hud.staff'))}</h5>${crew.join('')}`;
    if (!html) html = `<div class="sc idle"><span>${esc(t('hud.noContracts'))}</span><em>${cap('Tab')}</em></div>`;
    const side = this.$('.h-side');
    if (this.cache['.h-side'] !== html || side.clientHeight !== this.sideH) { this.setHtml('.h-side', html); this.fitSide(side); }   // auch nach Größenänderung des Fensters neu einpassen
  }
  // passt nicht alles ins Fenster: hintere Karten auf Kopf + Fortschritt zusammenklappen (die erste bleibt immer ganz);
  // reicht das nicht, Zeilen, die unten nicht mehr ganz hineinpassen, ausblenden (vorher halb abgeschnitten) – samt Überschrift ohne Zeilen
  fitSide(side) {
    const cards = [...side.querySelectorAll('.oc')];
    for (const c of cards) c.classList.remove('mini');
    for (const el of side.children) el.hidden = false;
    for (let i = cards.length - 1; i > 0 && side.scrollHeight > side.clientHeight + 1; i--) cards[i].classList.add('mini');
    if (side.scrollHeight > side.clientHeight + 1) {
      const bot = side.getBoundingClientRect().top + side.clientHeight, els = [...side.children];
      for (const el of els) if (el !== els[0] && el !== cards[0] && el.getBoundingClientRect().bottom > bot + 1) el.hidden = true;
      for (let i = els.length - 1; i >= 0; i--) { const el = els[i]; if (el.tagName !== 'H5' || el.hidden) continue; let n = el.nextElementSibling; while (n && n.tagName !== 'H5' && n.hidden) n = n.nextElementSibling; if (!n || n.tagName === 'H5') el.hidden = true; }
    }
    this.sideH = side.clientHeight;
  }

  // =====================================================================
  // Laptop
  // =====================================================================
  renderLaptop() {
    const t = this.app.t, eco = this.app.eco, tabs = [['contracts', 'doc'], ['shop', 'cart'], ['fleet', 'map'], ['upgrades', 'wrench'], ['staff', 'user'], ['software', 'chip'], ['lab', 'flask'], ['store', 'store'], ['books', 'book'], ...(this.extTabs || []).map(x => [x.id, x.icon])];   // extTabs: Reiter anderer Module (ev_board.js: Pinnwand)
    const tt = this.tut.tab();
    this.$('.lt-tabs').innerHTML = tabs.map(([id, icn]) => {
      let badge = '';
      if (id === 'contracts') { const n = eco.offers().length; badge = `<sup>${n}</sup>`; }
      if (id === 'shop' && Object.keys(this.cart).length) badge = `<sup>${Object.values(this.cart).reduce((a, b) => a + b, 0)}</sup>`;
      if (id === 'upgrades') { const n = eco.upgradeList().filter(u => this.buyable(u)).length; if (n) badge = `<sup class="hot">${n}</sup>`; }
      if (id === 'staff' && eco.staffCount()) badge = `<sup class="${eco.S.strike ? 'bad' : ''}">${eco.staffCount()}</sup>`;
      if (id === 'software') { const n = ['autoDispatch', 'reorder', 'accept', 'insure'].filter(r => eco.ruleActive(r)).length; if (n) badge = `<sup>${n}</sup>`; }
      if (id === 'lab' && eco.has('z_lab')) { const n = (this.app.lab?.state?.().stations || []).filter(x => x.phase === 'ready' || x.careOpen).length; if (n) badge = `<sup class="hot">${n}</sup>`; }
      if (id === 'store' && eco.has('shop')) { const n = (this.app.shop?.state?.().customers || []).filter(c => c.st === 'window' || c.st === 'queue').length; if (n) badge = `<sup>${n}</sup>`; }
      if (id === 'books' && eco.heat?.() >= HEAT.warn) badge = `<sup class="bad">${ic('flame')}</sup>`;
      const xt = this.extTabs?.find(x => x.id === id); if (xt?.badge) badge = xt.badge();
      const dim = (id === 'lab' && !eco.has('z_lab')) || (id === 'store' && !eco.has('shop'));
      return `<button class="${this.tab === id ? 'on' : ''}${tt === id && this.tab !== id ? ' hint' : ''}${dim ? ' dim' : ''}" data-act="tab" data-tab="${id}" title="${esc(t('lt.tab.' + id))}">${ic(icn)}<span>${esc(t('lt.tab.' + id))}</span>${badge}</button>`;
    }).join('');
    this.renderLtStat();
    const body = this.$('.lt-body'), y = this.tab === this.ltTab ? body.scrollTop : 0;
    body.className = 'lt-body tab-' + this.tab;
    if (this.tab === 'contracts') body.innerHTML = this.tabContracts();
    else if (this.tab === 'shop') { body.innerHTML = this.tabShop(); this.renderShopGrid(); this.renderInfo(); this.renderCart(); }
    else if (this.tab === 'fleet') body.innerHTML = this.tabFleet();
    else if (this.tab === 'upgrades') body.innerHTML = this.tabUpgrades();
    else if (this.tab === 'staff') body.innerHTML = this.tabStaff();
    else if (this.tab === 'software') body.innerHTML = this.tabSoftware();
    else if (this.tab === 'lab') body.innerHTML = this.tabLab();
    else if (this.tab === 'store') body.innerHTML = this.tabStore();
    else if (this.extTabs?.some(x => x.id === this.tab)) body.innerHTML = this.extTabs.find(x => x.id === this.tab).render();
    else body.innerHTML = this.tabBooks();
    padDom(body);   // Controller: Tastennamen in Hinweisen → Symbole
    body.scrollTop = y; this.ltTab = this.tab;              // Scrollstand bleibt beim Neuzeichnen
    this.ltSig = this.sig(); this.tour.render();
  }
  renderLtStat() {
    const e = this.app.eco, t = this.app.t;
    this.$('.lt-stat').innerHTML = `<span class="m${e.S.money < 0 ? ' neg' : ''}">${money(e.S.money)}</span><span>${esc(t('hud.lvlShort', { n: e.level() }))}</span><span>${ic('clock')}${clock(e.S.time)}</span>`
      + (e.heat && (e.heat() > .5 || e.has('z_lab') || e.has('shop')) ? `<span class="hs${e.heat() >= HEAT.warn ? ' hot' : ''}">${ic('flame')}${Math.round(e.heat())}</span>` : '');
  }
  sig() {
    const e = this.app.eco, S = e.S;
    return [this.tab, S.money, e.level(), S.offers.map(o => o.id).join(), S.active.map(c => c.id + c.status).join(), S.orders.length, S.trucks.map(x => x.status).join(), this.tut.step(),
      Object.keys(S.upgrades).length, e.staffCount(), S.strike, JSON.stringify(S.rules), this.tripLog.length, Math.round(e.heat?.() || 0), JSON.stringify(S.shop?.prices || {})].join('|');
  }
  tickLaptop(dt) {
    this.ltT += dt; if (this.ltT < .5) return; this.ltT = 0;
    const s = this.sig(), body = this.$('.lt-body'), act = document.activeElement;
    // Regler/Auswahl in Bedienung → nicht neu zeichnen
    const busy = act && body.contains(act) && (act.tagName === 'SELECT' || (act.tagName === 'INPUT' && (act.type === 'range' || act.type === 'search' || act.type === 'text')));   // Texteingabe (Firmenname) nicht wegzeichnen
    if (!busy && (this.tab === 'fleet' || this.tab === 'lab' || this.tab === 'store' || this.extTabs?.some(x => x.live && x.id === this.tab) || (s !== this.ltSig && this.tab !== 'shop'))) { this.renderLaptop(); return; }
    this.renderLtStat();
    const S = this.app.eco.S;
    for (const el of this.el.querySelectorAll('[data-exp]')) el.textContent = clock(+el.dataset.exp - S.time);
    if (this.tab === 'staff') this.tickStaff();
    if (this.tab === 'shop' && s !== this.ltSig) { this.ltSig = s; this.renderCart(); }
  }
  // Ausbau jetzt kaufbar? (Stufe, Voraussetzung, Geld)
  buyable(u) { return !u.owned && !u.locked && u.needOk && this.app.eco.S.money >= u.cost; }

  // ---------- a) Aufträge ----------
  lineHtml(l, cls = '') {
    const t = this.app.t, k = kindOf(l.key);
    const base = k.t === 'w' ? WEAPONS[k.id].name : itemName(t, { key: l.key, mods: [] });
    return `<li class="${cls}"><b>${l.qty}×</b><span>${esc(base)}</span>${(l.mods || []).map(m => `<em class="chip">${esc(t('mod.' + m))}</em>`).join('')}</li>`;
  }
  tabContracts() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, free = a.freePack() >= 0, tutAcc = this.tut.id() === 'accept';
    const offers = eco.offers().map(o => {
      const R = REGIONS[o.region];
      return `<article class="ticket${o.tutorial ? ' tut' : ''}${o.tutorial && tutAcc ? ' pulse' : ''}">
        <header><div><small>${esc(t('lt.client'))}</small><b>${esc(t('client.' + o.client))}</b></div><div class="tk-id">${cid3(o.id)}</div></header>
        <div class="tk-reg">${ic('pin')}${esc(t('region.' + o.region))}${R.bonus ? `<em>+${Math.round(R.bonus * 100)} %</em>` : ''}<span>${ic('clock')}${o.exp == null ? esc(t('lt.noExp')) : `<span data-exp="${o.exp}">${clock(o.exp - S.time)}</span>`}</span></div>
        <ul class="tk-lines">${o.lines.map(l => this.lineHtml(l)).join('')}</ul>
        <footer><div class="tk-pay"><small>${esc(t('lt.pay'))}</small><b>${money(o.pay)}</b></div><div class="tk-xp"><small>${esc(t('lt.rep'))}</small><b>+${o.xp}</b></div>
          <button class="btn hz" data-act="accept" data-id="${o.id}"${free ? '' : ' disabled'}>${ic('check')}${esc(t('lt.accept'))}</button></footer>
        ${o.tutorial ? `<div class="tk-stamp">${esc(t('lt.tutStamp'))}</div>` : ''}</article>`;
    }).join('') || `<div class="empty">${esc(t('lt.noOffers'))}</div>`;
    const active = eco.contracts().map(c => {
      const C = a.cases.ofContract(c.id), onTruck = S.trucks.find(x => x.load.includes(c.id));
      let what = '', can = c.status === 'open' || c.status === 'sealed';
      if (c.status === 'open' && C) {
        const s = a.cases.status(C);
        what = s.done ? `<div class="ac-ok">${ic('check')}${esc(t('lt.readySeal'))}</div>`
          : `<ul class="tk-lines miss">${s.rem.map(l => this.lineHtml(l)).join('')}${s.extra.map(e => `<li class="bad"><b>✕</b><span>${esc(lineName(t, e))}</span></li>`).join('')}</ul>`;
      } else if (c.status === 'sealed') what = `<div class="ac-ok">${ic('crate')}${esc(t('lt.sealedHint'))}</div>`;
      else if (onTruck) { const at = eco.eta(onTruck).arrive; what = `<div class="ac-ok">${ic('truck')}${esc(t('lt.onTruck', { n: onTruck.id + 1 }))} · <span data-exp="${at}">${clock(at - S.time)}</span></div>`; can = false; }
      return `<article class="act ${c.status}"><header><b>${cid3(c.id)}</b><span>${esc(t('client.' + c.client))} · ${esc(t('region.' + c.region))}</span><em class="st">${esc(t('status.' + c.status))}</em></header>
        <div class="ac-meta"><span>${esc(t('lt.station', { n: c.station + 1 }))}</span><span>${money(c.pay)}</span><span>+${c.xp} ${esc(t('lt.repShort'))}</span></div>${what}${this.whoHtml(c, can)}
        ${can ? `<button class="btn ghost sm" data-act="cancelC" data-id="${c.id}">${ic('x')}${esc(t('lt.cancel'))}</button>` : ''}</article>`;
    }).join('') || `<div class="empty">${esc(t('lt.noActive'))}</div>`;
    return `<div class="cols2"><section><h3>${esc(t('lt.offers'))}<small>${esc(t('lt.offersSub'))}</small></h3>${free ? '' : `<div class="warnbar">${ic('warn')}${esc(t('err.noStation'))}</div>`}<div class="tickets">${offers}</div></section>
      <section><h3>${esc(t('lt.active'))}<small>${esc(t('lt.activeSub', { n: eco.packCount() }))}</small></h3><div class="acts">${active}</div></section></div>`;
  }

  // ---------- b) Großhandel ----------
  tabShop() {
    const t = this.app.t, eco = this.app.eco, cats = [['w', 'lt.cat.w'], ['k', 'lt.cat.k'], ['m', 'lt.cat.m'], ['a', 'lt.cat.a'], ['g', 'lt.cat.g'], ['v', 'lt.cat.v'], ['c', 'lt.cat.c'], ['r', 'lt.cat.r'], ['i', 'lt.cat.i']];   // g/v/c: Magazine, Westen, Putzzeug (defense) · r: Nachfüllsets (consume.js)
    // lab-ui: Labor-Bedarf vom Schattenlieferanten (gesperrt ohne Laborraum)
    const sup = this.shopCat !== 'i' ? '' : eco.has('z_lab') ? `<div class="supbar">${ic('flask')}<b>${esc(t('lu.supplier'))}</b><span>${esc(t('lu.supplierD'))}</span></div>`
      : `<div class="warnbar">${ic('lock')}<span><b>${esc(t('lu.supplier'))}</b> · ${esc(t('lu.supplierLock'))}</span><button class="btn ghost sm" data-act="gotoTab" data-tab="upgrades" data-c="lab">${ic('wrench')}${esc(t('lu.toUp'))}</button></div>`;
    return `<div class="shop"><div class="shop-l"><div class="shop-bar"><div class="seg">${cats.map(([c, k]) => `<button class="${this.shopCat === c ? 'on' : ''}${c === 'i' ? ' lab' : ''}" data-act="cat" data-c="${c}">${c === 'i' ? ic(eco.has('z_lab') ? 'flask' : 'lock') : ''}${esc(t(k))}</button>`).join('')}</div>
      <input type="search" id="shopQ" placeholder="${esc(t('lt.search'))}" value="${esc(this.shopQ)}" autocomplete="off"></div>
      ${this.shopCat === 'k' ? `<div class="tipbar">${ic('star')}${esc(t('lt.kitTip'))}</div>` : ''}${sup}
      <div class="bulkbar">${ic('down')}<b>${esc(t('ui2.shop.bulk'))}</b>${[...BULK].sort((x, y) => x.min - y.min).map(b => `<span>${esc(t('ui2.shop.from', { n: b.min, p: Math.round(b.off * 100) }))}</span>`).join('')}</div><div class="shop-grid"></div></div>
      <div class="shop-r"><div class="cart"></div><div class="info"></div></div></div>`;
  }
  itemTitle(key) { return itemName(this.app.t, { key, mods: [] }); }
  itemSub(key) {
    const t = this.app.t, k = kindOf(key);
    if (k.t === 'w' || k.t === 'k') return `${t('cls.' + k.cls)} · ${AMMO[WEAPONS[k.id].ammo].name}`;
    if (k.t === 'm') return `${t('mslot.' + modSlotLabel(k.id))} · ${MODS[k.id].fits.map(c => t('cls.' + c)).join(', ')}`;
    if (k.lab) { const st = this.labUse(key); return t('lu.sub.' + k.t) + (st.length ? ' · ' + st.map(x => t('lab.st.' + x)).join(', ') : ''); }
    if (k.t === 'g') return t('lt.magSub', { n: k.cap, cal: AMMO[k.cal].name });   // defense
    if (k.t === 'v') return t('lt.vestSub', { n: k.ap });
    if (k.t === 'c') return t('lt.cleanSub');
    if (k.t === 'r') return t('cons.rSub', { name: t('cons.st.' + k.at), n: Object.values(k.fill).reduce((x, y) => x + y, 0) });   // Nachfüllset (consume.js)
    return t('lt.ammoBox');
  }
  // Stationen, die eine Labor-Ware verbrauchen (Zutat/Zwischenprodukt) bzw. herstellen (Ware: Packtisch)
  labUse(key) {
    const k = kindOf(key);
    if (k.t === 'd') return ['packtable'];
    return Object.keys(LAB_RECIPES).filter(s => { const r = LAB_RECIPES[s]; return r.in[key] || (k.t === 'b' && r.in['b:*']); });
  }
  shopItems() {
    const q = this.shopQ.trim().toLowerCase();
    return this.app.eco.shopList().filter(s => s.key[0] === this.shopCat && (!q || (this.itemTitle(s.key) + ' ' + this.itemSub(s.key)).toLowerCase().includes(q)))
      .sort((x, y) => x.locked - y.locked || x.lvl - y.lvl || x.price - y.price);
  }
  renderShopGrid() {
    const g = this.$('.shop-grid'); if (!g) return;
    const t = this.app.t, list = this.shopItems();
    g.innerHTML = list.map(s => {
      const n = this.cart[s.key] || 0;
      return `<div class="it${s.locked ? ' locked' : ''}${n ? ' incart' : ''}${this.shopSel === s.key ? ' sel' : ''}" data-sel="${s.key}" data-act="sel">
        <div class="it-ic">${this.glyph(s.key)}</div><div class="it-m"><b>${esc(this.itemTitle(s.key))}</b><small>${esc(this.itemSub(s.key))}</small></div>
        <div class="it-r"><span class="price">${money(s.price)}</span>${s.locked ? `<span class="lk">${ic('lock')}${esc(isLabKey(s.key) && !this.app.eco.has('z_lab') ? t('lu.i.lab') : t('hud.lvlShort', { n: s.lvl }))}</span>`
          : `<span class="qty">${n ? `<button class="q" data-act="sub" data-key="${s.key}">${ic('minus')}</button><i>${n}</i>` : ''}<button class="q add" data-act="add" data-key="${s.key}">${ic('plus')}</button></span>`}</div></div>`;
    }).join('') || `<div class="empty">${esc(t('lt.noHits'))}</div>`;
    this.app.icons?.warm(list.map(s => s.key), () => { if (this.mode === 'laptop' && this.tab === 'shop') this.renderShopGrid(); });   // Bilder nach und nach rendern
  }
  // Kleine Silhouette je Warenart
  glyph(key) {
    const I = this.app.icons; if (I?.cv.has(key)) return `<img class="it-img" src="${I.get(key)}" alt="">`;   // gerendertes Warenbild, sobald vorhanden
    const k = kindOf(key);
    if (k.lab) return this.labGlyph(k);
    if (k.t === 'a') return `<svg viewBox="0 0 40 24"><rect x="6" y="6" width="28" height="14" rx="2" fill="#56603d"/><rect x="6" y="6" width="28" height="4" fill="#6b7750"/><rect x="16" y="3" width="8" height="4" rx="1" fill="#2b2e26"/><text x="20" y="17" font-size="5" text-anchor="middle" fill="#e7b21e" font-family="Barlow Condensed">${esc(AMMO[k.id].name)}</text></svg>`;
    if (k.t === 'k') return `<svg viewBox="0 0 40 24"><path d="M4 8l16-5 16 5v11l-16 4-16-4z" fill="#b89a68"/><path d="M4 8l16 4 16-4M20 12v11" stroke="#7d6845" stroke-width="1" fill="none"/><rect x="9" y="12" width="7" height="4" fill="#ece4cf"/></svg>`;
    if (k.t === 'm') { const s = MODS[k.id].slot; return `<svg viewBox="0 0 40 24">${s === 'optic' ? '<rect x="8" y="8" width="24" height="8" rx="4" fill="#2c3035"/><rect x="14" y="16" width="10" height="3" fill="#2c3035"/><circle cx="31" cy="12" r="3" fill="#7fb6d8"/>'
      : s === 'muzzle' ? '<rect x="6" y="9" width="28" height="6" rx="2" fill="#2c3035"/><path d="M10 9v6M14 9v6M18 9v6" stroke="#555" stroke-width="1"/>' : s === 'under' ? '<rect x="12" y="5" width="16" height="4" fill="#2c3035"/><rect x="17" y="9" width="6" height="12" rx="2" fill="#3a3f45"/>'
      : s === 'mag' ? '<path d="M15 4h10l-2 17h-6z" fill="#2c3035"/>' : '<rect x="9" y="8" width="20" height="8" rx="2" fill="#2c3035"/><circle cx="29" cy="12" r="2.5" fill="#e7b21e"/>'}</svg>`; }
    const cls = k.cls, L = { pistol: 14, smg: 22, rifle: 30, shotgun: 30, precision: 34, heavy: 32 }[cls] || 26, x0 = 20 - L / 2;
    return `<svg viewBox="0 0 40 24"><rect x="${x0}" y="8" width="${L}" height="4" rx="1" fill="#2c3035"/><path d="M${x0 + L * .35} 12h4l-1.5 8h-3z" fill="#2c3035"/>${cls !== 'pistol' ? `<path d="M${x0} 9h-3v6l3-1z" fill="#3a3f45"/>` : ''}${cls === 'smg' || cls === 'rifle' ? `<rect x="${x0 + L * .5}" y="12" width="3" height="6" fill="#3a3f45"/>` : ''}${cls === 'precision' ? `<rect x="${x0 + L * .3}" y="5" width="10" height="3" rx="1.5" fill="#3a3f45"/>` : ''}${cls === 'heavy' ? `<rect x="${x0 + L * .45}" y="12" width="6" height="6" fill="#56603d"/>` : ''}</svg>`;
  }
  // Ersatzbild für Labor-Waren (bis das gerenderte Warenbild da ist): Kanister / Schachtel / Tütchen / Döschen / Blech
  labGlyph(k) {
    const col = { reag_a: '#3f7fd0', reag_b: '#7d8790', fert: '#5c9b3a', dye: '#e2589a', cat: '#c9a227', base: '#e9e4d6', seeds: '#7a9b4a', bags: '#b89a68', haze: '#6aa84f', ice: '#7fc6e8', pills: '#ef7fb4' }[k.t === 'd' ? k.from : k.id] || '#9aa1a8';
    const gold = k.prime ? '<rect x="14" y="15" width="12" height="3" fill="#e7b21e"/>' : '';
    if (k.t === 'd') return k.from === 'pills' ? `<svg viewBox="0 0 40 24"><rect x="14" y="4" width="12" height="17" rx="2" fill="${col}"/><rect x="13" y="3" width="14" height="4" rx="1" fill="#eee"/>${gold}</svg>`
      : `<svg viewBox="0 0 40 24"><path d="M12 5h16l-1 15H13z" fill="#dfe6ea" opacity=".85"/><rect x="14" y="9" width="12" height="9" fill="${col}"/><path d="M12 5h16v2H12z" fill="#c03"/>${gold}</svg>`;
    if (k.t === 'b') return `<svg viewBox="0 0 40 24"><rect x="5" y="12" width="30" height="7" rx="1" fill="#8a9096"/><path d="M8 13h24v4H8z" fill="${col}"/></svg>`;
    if (['reag_a', 'reag_b', 'fert'].includes(k.id)) return `<svg viewBox="0 0 40 24"><path d="M13 5h11l3 3v14H13z" fill="${col}"/><rect x="15" y="2" width="5" height="3" fill="#333"/><rect x="15" y="11" width="9" height="6" fill="#ece4cf"/><path d="M17 12l2.5 4h-5z" fill="#d9533b"/></svg>`;
    if (k.id === 'dye') return `<svg viewBox="0 0 40 24"><path d="M17 4h6v4l2 3v11H15V11l2-3z" fill="${col}"/><rect x="17" y="2" width="6" height="3" fill="#333"/></svg>`;
    if (k.id === 'base') return `<svg viewBox="0 0 40 24"><path d="M9 6c4-2 18-2 22 0l1 15H8z" fill="${col}"/><path d="M14 10h12v5H14z" fill="#c8c0aa"/></svg>`;
    return `<svg viewBox="0 0 40 24"><rect x="9" y="7" width="22" height="14" rx="1" fill="${col}"/><path d="M9 7l3-3h16l3 3" fill="none" stroke="#2c3035" stroke-width="1"/><rect x="14" y="11" width="12" height="5" fill="#ece4cf"/></svg>`;
  }
  renderInfo() {
    const box = this.$('.info'); if (!box) return;
    const t = this.app.t, key = this.shopSel;
    if (!key) { box.innerHTML = `<div class="info-empty">${ic('doc')}<span>${esc(t('lt.infoHint'))}</span></div>`; return; }
    const k = kindOf(key), rows = [];
    if (k.t === 'w' || k.t === 'k') {
      const W = WEAPONS[k.id];
      rows.push([t('lt.i.cls'), t('cls.' + W.cls)], [t('lt.i.cal'), AMMO[W.ammo].name], [t('lt.i.mounts'), W.mounts.length ? W.mounts.map(s => t('mslot.' + slotLabel(s, W.cls))).join(', ') : '—']);
      rows.push([t('lt.i.full'), money(W.buy)], [t('lt.i.kit'), `${money(W.kit)} <em class="good">−${Math.round((1 - W.kit / W.buy) * 100)} %</em>`]);
      const mods = MOD_IDS.filter(m => fitsMod(k.id, m));
      rows.push([t('lt.i.mods'), mods.length ? mods.map(m => `<em class="chip">${esc(t('mod.' + m))}</em>`).join('') : '—']);
    } else if (k.t === 'm') {
      const M = MODS[k.id], ws = Object.keys(WEAPONS).filter(w => fitsMod(w, k.id));
      rows.push([t('lt.i.slot'), t('mslot.' + modSlotLabel(k.id))], [t('lt.i.fits'), ws.map(w => `<em class="chip">${esc(WEAPONS[w].name)}</em>`).join('')], [t('lt.i.price'), money(M.buy)]);
    } else if (k.lab) {
      const use = this.labUse(key);
      if (k.t === 'd') rows.push([t('lu.i.sell'), money(k.sell)], [t('lu.i.from'), t('lab.st.packtable')]);
      else if (use.length) rows.push([t('lu.i.used'), use.map(s => `<em class="chip">${esc(t('lab.st.' + s))}</em>`).join('')]);
      if (k.buyable) rows.push([t('lt.i.price'), money(k.buy)]);
      if (!this.app.eco.has('z_lab')) rows.push([t('lu.i.lab'), `<span class="neg">${esc(t('lu.i.needLab'))}</span>`]);
    } else {
      const ws = Object.keys(WEAPONS).filter(w => WEAPONS[w].ammo === k.id);
      rows.push([t('lt.i.cal'), AMMO[k.id].name], [t('lt.i.for'), ws.map(w => `<em class="chip">${esc(WEAPONS[w].name)}</em>`).join('')], [t('lt.i.price'), money(AMMO[k.id].buy)]);
    }
    rows.push([t('lt.i.level'), t('hud.lvlShort', { n: k.lvl })], [t('lt.i.hand'), String(k.hand)]);
    box.innerHTML = `<div class="info-h"><div class="it-ic">${this.glyph(key)}</div><div><small>${esc(t('lt.cat.' + k.t))}</small><b>${esc(this.itemTitle(key))}</b></div></div>
      <table>${rows.map(([a, b]) => `<tr><th>${esc(a)}</th><td>${/<em|<span/.test(b) ? b : esc(b)}</td></tr>`).join('')}</table>${k.t === 'k' ? `<p class="pg-note">${esc(t('lt.kitNote'))}</p>` : ''}`;
  }
  renderCart() {
    const box = this.$('.cart'); if (!box) return;
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, keys = Object.keys(this.cart);
    // Preise mit Mengenrabatt je Ware (eco.price), Listenpreis zum Vergleich
    const total = keys.reduce((s, k) => s + eco.price(k, this.cart[k]), 0), full = keys.reduce((s, k) => s + kindOf(k).buy * this.cart[k], 0), after = S.money - total;
    const tutOrd = this.tut.id() === 'order', tiers = [...BULK].sort((x, y) => x.min - y.min);
    const lines = keys.map(k => {
      const q = this.cart[k], off = eco.bulkOff(q), nx = tiers.find(b => b.min > q && b.off > off), list = kindOf(k).buy * q;
      const hint = off ? `<em class="off">−${Math.round(off * 100)} %</em>` : nx && nx.min - q <= 5 ? `<em class="next">${esc(t('ui2.shop.next', { n: nx.min - q, p: Math.round(nx.off * 100) }))}</em>` : '';
      return `<li class="${off ? 'disc' : ''}"><span class="n">${esc(this.itemTitle(k))}${hint}</span><span class="qty"><button class="q" data-act="sub" data-key="${k}">${ic('minus')}</button><i>${q}</i><button class="q" data-act="add" data-key="${k}">${ic('plus')}</button><button class="q x10" data-act="add" data-key="${k}" data-n="10">+10</button></span><b>${off ? `<s>${money(list)}</s>` : ''}${money(eco.price(k, q))}</b></li>`;
    }).join('');
    const pend = S.orders.map(o => `<li>${ic('clock')}<span>${esc(t('lt.pending', { n: o.lines.reduce((x, l) => x + l.qty, 0) }))}</span><b data-exp="${o.at}">${clock(o.at - S.time)}</b></li>`).join('');
    box.innerHTML = `<h4>${ic('cart')}${esc(t('lt.cart'))}${keys.length ? `<button class="link" data-act="clearCart">${esc(t('lt.clear'))}</button>` : ''}</h4>
      <div class="need"><button class="btn ghost sm${tutOrd ? ' pulse' : ''}" data-act="need" data-kits="1" title="${esc(t('lt.needHint'))}">${ic('wrench')}${esc(t('lt.needKits'))}</button><button class="btn ghost sm" data-act="need" data-kits="0" title="${esc(t('lt.needHint'))}">${ic('crate')}${esc(t('lt.needFull'))}</button></div>
      ${keys.length ? `<ul class="cart-l">${lines}</ul>` : `<div class="empty sm">${esc(t('lt.cartEmpty'))}</div>`}
      <div class="cart-sum"><div><span>${esc(t('lt.total'))}</span><b>${money(total)}</b></div>${full > total ? `<div class="saved"><span>${esc(t('ui2.shop.saved'))}</span><b><s>${money(full)}</s> −${money(full - total)}</b></div>` : ''}<div class="${after < 0 ? 'neg' : ''}"><span>${esc(t('lt.after'))}</span><b>${money(after)}</b></div>
        <div><span>${esc(t('lt.eta'))}</span><b>${clock(eco.deliveryDelay())}</b></div></div>
      <button class="btn hz wide" data-act="order"${!keys.length || after < 0 ? ' disabled' : ''}>${ic('truck')}${esc(t('lt.order'))}</button>
      ${pend ? `<ul class="pend">${pend}</ul>` : ''}`;
  }
  // Was offene Aufträge noch brauchen (Bausatz-Weg oder komplett)
  needCart(kits) {
    const a = this.app, eco = a.eco, out = {}, add = (k, n) => { if (eco.unlocked(k)) out[k] = (out[k] || 0) + n; };
    for (const c of eco.contracts()) {
      if (c.status !== 'open') continue;
      const C = a.cases.ofContract(c.id), rem = C ? a.cases.status(C).rem : c.lines;
      for (const l of rem) {
        const k = kindOf(l.key);
        if (k.t === 'w') { add(kits ? 'k:' + k.id : l.key, l.qty); for (const m of l.mods || []) add('m:' + m, l.qty); }
        else if (k.buyable) add(l.key, l.qty);              // Labor-Ware (d:/b:) entsteht im Labor, nicht bestellbar
      }
    }
    return out;
  }

  // ---------- c) Flotte ----------
  mapBase() {
    if (this.cache.map) return this.cache.map;
    const X = x => x * 1.6;
    // Küstenlinie per Mittelpunkt-Verschiebung (fester Seed)
    const blob = (pts, seed, amp, sub = 3) => {
      let P = pts.map(p => [X(p[0]), p[1]]), r = seed;
      const rnd = () => (r = (r * 16807) % 2147483647) / 2147483647;
      for (let k = 0; k < sub; k++) {
        const Q = [];
        for (let i = 0; i < P.length; i++) {
          const p = P[i], q = P[(i + 1) % P.length], dx = q[0] - p[0], dy = q[1] - p[1], L = Math.hypot(dx, dy) || 1, o = (rnd() - .5) * L * amp;
          Q.push(p, [(p[0] + q[0]) / 2 - dy / L * o, (p[1] + q[1]) / 2 + dx / L * o]);
        }
        P = Q;
      }
      return 'M' + P.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L') + 'Z';
    };
    const land = blob([[26, 10], [40, 5], [58, 7], [72, 10], [86, 17], [93, 30], [89, 43], [95, 56], [88, 69], [81, 80], [69, 89], [55, 93], [44, 92], [35, 88], [31, 79], [26, 70], [25, 62], [27, 56], [22, 49], [26, 40], [21, 31], [24, 20]], 7, .38);
    const isles = [blob([[9, 25], [14, 22], [18, 26], [16, 31], [11, 31]], 11, .45), blob([[14, 34], [19, 33], [20, 38], [15, 39]], 23, .5), blob([[6, 35], [9, 34], [10, 38], [6, 39]], 31, .5),
      blob([[92, 84], [97, 82], [98, 88], [93, 90]], 41, .5), blob([[60, 0.5], [66, 1], [65, 3], [60, 3]], 5, .4)];
    const lake = blob([[60, 50], [64, 49], [65, 53], [61, 54]], 17, .4), lake2 = blob([[40, 30], [44, 29], [45, 33], [41, 34]], 13, .4);
    const mtn = (x, y, s = 2.4) => `<path d="M${X(x) - s} ${y + s * .7}L${X(x)} ${y - s * .8}L${X(x) + s} ${y + s * .7}" />`;
    const mtns = [[72, 24], [76, 22], [80, 26], [74, 34], [82, 33], [70, 30], [48, 12], [53, 13], [57, 11], [86, 40]].map(([x, y]) => mtn(x, y)).join('');
    const trees = [[44, 18], [46, 22], [40, 22], [36, 26], [56, 22], [33, 40], [30, 46], [38, 46]].map(([x, y]) => `<circle cx="${X(x)}" cy="${y}" r="1.1"/>`).join('');
    const dunes = [[66, 66], [71, 74], [76, 66], [64, 74], [74, 79], [79, 72]].map(([x, y]) => `<path d="M${X(x) - 2.4} ${y}q2.4 -2 4.8 0"/>`).join('');
    let grid = ''; for (let x = 10; x < 160; x += 16) grid += `<path d="M${x} 0V100"/>`; for (let y = 10; y < 100; y += 15) grid += `<path d="M0 ${y}H160"/>`;
    const H = [X(HOME.x), HOME.y];
    const roads = REGION_IDS.filter(r => r !== 'islands').map(r => { const R = REGIONS[r]; return `<path d="M${H[0]} ${H[1]}Q${(H[0] + X(R.x)) / 2 + (R.y - HOME.y) * .25} ${(H[1] + R.y) / 2 - (R.x - HOME.x) * .15} ${X(R.x)} ${R.y}"/>`; }).join('')
      + `<path class="ferry" d="M${H[0]} ${H[1]}Q${X(30)} ${44} ${X(14)} ${30}"/>`;
    this.cache.map = `<defs><pattern id="hatch" width="2.4" height="2.4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V2.4" stroke="#20313b" stroke-width=".5"/></pattern>
        <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient></defs>
      <rect width="160" height="100" fill="#16242c"/><rect width="160" height="100" fill="url(#hatch)"/>
      <g class="grid">${grid}</g>
      <g class="coast2"><path d="${land}"/>${isles.map(d => `<path d="${d}"/>`).join('')}</g>
      <g class="land"><path d="${land}"/>${isles.map(d => `<path d="${d}"/>`).join('')}</g>
      <g class="lake"><path d="${lake}"/><path d="${lake2}"/></g>
      <g class="mtn">${mtns}</g><g class="tree">${trees}</g><g class="dune">${dunes}</g>
      <g class="roads">${roads}</g>
      <rect width="160" height="100" fill="url(#vig)"/>
      <g class="compass" transform="translate(150 13)"><circle r="7"/><path d="M0 -6L1.6 0L0 6L-1.6 0Z"/><text y="-8.2">N</text></g>
      <g class="scalebar" transform="translate(8 92)"><path d="M0 0H20M0 -1V1M10 -1V1M20 -1V1"/><text x="10" y="-2">50 km</text></g>`;
    return this.cache.map;
  }
  tabFleet() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, X = x => x * 1.6, H = [X(HOME.x), HOME.y];
    const bez = (R, f) => { const c = [(H[0] + X(R.x)) / 2 + (R.y - HOME.y) * .25, (H[1] + R.y) / 2 - (R.x - HOME.x) * .15], u = 1 - f; return [u * u * H[0] + 2 * u * f * c[0] + f * f * X(R.x), u * u * H[1] + 2 * u * f * c[1] + f * f * R.y]; };
    const busy = new Set(S.trucks.filter(x => x.status !== 'dock').flatMap(x => x.stops || []));
    const regions = REGION_IDS.map(r => { const R = REGIONS[r], on = busy.has(r);
      return `<g class="reg${on ? ' on' : ''}" transform="translate(${X(R.x)} ${R.y})"><circle r="${on ? 2.2 : 1.6}"/><circle class="ring" r="3.6"/><text y="-3.6">${esc(t('region.' + r).toUpperCase())}</text>${R.bonus ? `<text class="b" y="5.4">+${Math.round(R.bonus * 100)}%</text>` : ''}</g>`; }).join('');
    const BY = busy.has('buyer'), buyer = `<g class="reg buyer${BY ? ' on' : ''}" transform="translate(${X(BUYER.x)} ${BUYER.y})"><rect x="-1.7" y="-1.7" width="3.4" height="3.4" rx=".5"/><circle class="ring" r="3.6"/><text y="-3.6">${esc(t('region.buyer').toUpperCase())}</text><text class="b" y="1">$</text></g>`;
    let trucks = '', routes = '';
    for (const x of S.trucks) {
      if (x.status === 'dock' || !x.dest) continue;
      const ph = eco.truckPhase(x), R = REGIONS[x.dest] || BUYER;   // dest 'buyer': nur Ankauf
      let f = 0; if (ph.phase === 'away') f = ph.p < .5 ? ph.p * 2 : 2 - ph.p * 2; else if (x.status === 'back') f = 0;
      const p = x.dest === 'islands' ? [H[0] + (X(R.x) - H[0]) * f, H[1] + (R.y - H[1]) * f] : bez(R, f);
      routes += x.dest === 'islands' ? `<path class="route" d="M${H[0]} ${H[1]}L${X(R.x)} ${R.y}"/>` : `<path class="route" d="M${H[0]} ${H[1]}Q${(H[0] + X(R.x)) / 2 + (R.y - HOME.y) * .25} ${(H[1] + R.y) / 2 - (R.x - HOME.x) * .15} ${X(R.x)} ${R.y}"/>`;
      trucks += `<g class="trk${ph.hold ? ' hold' : ''}" transform="translate(${p[0].toFixed(2)} ${p[1].toFixed(2)})">${ph.hold ? '<circle class="pulse" r="3.2"/>' : ''}<circle r="3.2"/><text y="1.3">${x.id + 1}</text>${ph.hold ? '<text class="bang" x="3.6" y="-2.4">!</text>' : ''}</g>`;
    }
    const home = `<g class="home" transform="translate(${H[0]} ${H[1]})"><rect x="-2.6" y="-2.6" width="5.2" height="5.2" transform="rotate(45)"/><text y="6.8">${esc(t('lt.home'))}</text></g>`;
    const svg = `<svg class="map" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid meet">${this.mapBase()}<g class="routes">${routes}</g>${regions}${buyer}${home}${trucks}</svg>`;
    // Liste der Lkw: Typ + Ladekapazität, Restzeit aus eco.eta(), Halt (Zoll/Panne) sichtbar
    const kind = eco.truckKind(), cap = eco.truckCap();
    const kindTag = x => `<div class="tk-kind">${this.truckGlyph(kind)}<b>${esc(t('ui2.fl.kind.' + kind))}</b><span>${esc(t('ui2.fl.cap', { n: cap }))}</span>${eco.armored() && kind !== 'armor' ? `<em>${ic('shield')}${esc(t('ui2.fl.armored'))}</em>` : ''}${x?.insured ? `<em class="ins">${ic('shield')}${esc(t('ui2.fl.insured', { n: money(x.insured) }))}</em>` : ''}</div>`;
    const cards = [];
    for (let i = 0; i < 3; i++) {
      const x = S.trucks[i], T = a.stations.trucks[i];
      if (!x) { cards.push(`<article class="trk-c locked"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${ic('lock')}${esc(t('lt.truckLocked'))}</em></header><p class="pg-note">${esc(t('lt.truckBuy', { name: t('up.' + ('truck' + (i + 1))) }))}</p></article>`); continue; }
      const ph = eco.truckPhase(x);
      if (x.status === 'dock') {
        const on = T ? a.stations.casesOnBed(T) : [], sealed = on.filter(C => C.sealed).slice(0, cap), WC = a.woodcrate, wcs = T && WC ? WC.onBed(T) : [], sells = wcs.filter(W => W.sell);
        const ids = sealed.map(C => C.cid), go = ids.length || sells.length, fuel = go ? eco.fuelCost(ids, !!sells.length) : 0, trip = go ? eco.tripTime(ids, false, !!sells.length) : 0, prem = ids.length ? eco.insurePremium(ids) : 0;
        const list = on.map(C => { const c = eco.contract(C.cid); return `<li class="${C.sealed ? '' : 'bad'}">${ic('crate')}<b>${cid3(C.cid)}</b><span>${esc(c ? t('client.' + c.client) + ' → ' + t('region.' + c.region) : '')}</span><em>${esc(C.sealed ? t('status.sealed') : t('lt.notSealed'))}</em></li>`; }).join('')
          + wcs.map(W => { const its = WC.itemsIn(W); if (!W.sell) return `<li>${ic('crate')}<b>${esc(t(W.k === 'w' ? 'lt.buyer.w' : 'lt.buyer.a'))}</b><span>${esc(t('wc.onBed', { n: 1 }))} · ${its.length}</span><em></em></li>`;
            const q = WC.quote(W, its); return `<li class="sell">${ic('coin')}<b>${esc(t('lt.buyer.title'))}</b><span>${esc(t(W.k === 'w' ? 'lt.buyer.w' : 'lt.buyer.a'))} · ${q.n} · ${Math.round(q.rate * 100)} %</span><em>${money(q.pay)}</em></li>`; }).join('');
        const slots = Array.from({ length: cap }, (_, k) => `<i class="${k < sealed.length ? 'f' : k < on.length ? 'u' : ''}"></i>`).join('');
        cards.push(`<article class="trk-c dock"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${esc(t('phase.dock'))}</em></header>${kindTag(null)}
          <div class="ac-meta"><span class="bedcap">${slots}${esc(t('hud.truckLoad', { n: sealed.length, cap }))}</span>${go ? `<span>${esc(t('lt.trip'))} ${clock(trip * 2)}</span><span>${esc(t('lt.fuel'))} ${money(fuel)}</span>${prem ? `<span>${ic('shield')}${money(prem)}</span>` : ''}` : ''}</div>
          ${list ? `<ul class="bed">${list}</ul>` : `<p class="pg-note">${esc(t('lt.bedEmpty'))}</p>`}
          <button class="btn hz${this.tut.id() === 'dispatch' && sealed.length ? ' pulse' : ''}" data-act="dispatch" data-i="${i}"${sealed.length || wcs.length ? '' : ' disabled'}>${ic('play')}${esc(t('lt.dispatch'))}</button></article>`);
      } else {
        const back = x.status === 'back', E = eco.eta(x), d = x.delay || 0, rem = (back ? E.back : E.arrive) - S.time, TT = 2 * x.dur + d;
        const f = Math.min(1, Math.max(0, (S.time - x.t0) / TT)), mark = (x.dur + d) / TT;
        const label = ph.hold ? t('ui2.fl.hold.' + (HOLD_IC[ph.hold] ? ph.hold : 'hold')) : ph.phase === 'leaving' ? t('phase.leaving') : ph.phase === 'arriving' ? t('phase.arriving') : back ? t('phase.back') : t('phase.away');
        const hk = HOLD_IC[ph.hold] ? ph.hold : 'hold';
        const hold = ph.hold ? `<div class="hold ${hk}">${ic(HOLD_IC[hk])}<div><b>${esc(t('ui2.fl.holdNow', { name: t('ui2.fl.hold.' + hk), n: d }))}</b><span>${esc(t('region.' + x.dest))}</span></div></div>`
          : x.ev?.done && x.ev.kind !== 'robbery' ? `<div class="hold past">${ic(HOLD_IC[x.ev.kind] || 'clock')}<span>${esc(t('ui2.fl.after', { name: t('ui2.fl.hold.' + (HOLD_IC[x.ev.kind] ? x.ev.kind : 'hold')), n: d }))}</span></div>` : '';
        cards.push(`<article class="trk-c away${ph.hold ? ' held' : ''}"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${esc(label)}</em></header>${kindTag(x)}
          <div class="ac-meta"><span>${ic('pin')}${esc((x.stops || []).map(r => t('region.' + r)).join(' · '))}</span><span>${esc(back ? t('lt.etaHome') : t('lt.etaDest'))} <b class="eta" data-exp="${back ? E.back : E.arrive}">${clock(rem)}</b></span></div>
          ${hold}<div class="prog${ph.hold ? ' held' : ''}"><i style="width:${(f * 100).toFixed(1)}%"></i><b style="left:${(mark * 100).toFixed(1)}%"></b></div>
          <ul class="bed">${x.load.map(id => { const c = eco.contract(id); return `<li>${ic('crate')}<b>${cid3(id)}</b><span>${esc(c ? t('client.' + c.client) : t('status.shipped'))}</span><em>${c ? money(c.pay) : ''}</em></li>`; }).join('')}${x.sale ? `<li class="sell">${ic('coin')}<b>${esc(t('lt.buyer.title'))}</b><span>${esc(t('lt.buyer.load', { n: x.sale.n }))}</span><em>${money(x.sale.pay)}</em></li>` : ''}</ul></article>`);
      }
    }
    // Meldungen (Zoll, Panne, Überfall)
    const evs = this.tripLog.slice(-5).reverse().map(e => `<li class="${e.kind}">${ic(HOLD_IC[e.kind] || 'warn')}<span>${esc(this.evText(e))}</span><em>${clock(e.t)}</em></li>`).join('');
    const log = `<section class="evlog"><h4>${ic('doc')}${esc(t('ui2.fl.events'))}</h4>${evs ? `<ul>${evs}</ul>` : `<p class="pg-note">${esc(t('ui2.fl.noEvents'))}</p>`}</section>`;
    return `<div class="fleet"><div class="map-wrap">${svg}<div class="map-legend"><span><i class="lg-home"></i>${esc(t('lt.home'))}</span><span><i class="lg-reg"></i>${esc(t('lt.region'))}</span><span><i class="lg-trk"></i>${esc(t('lt.truckOnRoad'))}</span></div>${log}</div><div class="trk-list">${cards.join('')}${this.buyerBox()}</div></div>`;
  }
  // Großabnehmer (Flotte): Tageskurse, Erklärung, markierte Holzkisten mit erwartetem Erlös, Ladung unterwegs (woodcrate.js, Economy.buyer*)
  buyerBox() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, WC = a.woodcrate, pct = x => Math.round(x * 100) + ' %';
    const rate = k => `<span class="br"><b>${esc(t('lt.buyer.' + k))}</b><i>${pct(eco.buyerRate(k))}</i><em>${esc(t('lt.buyer.of'))}</em></span>`;
    const next = dayStartAt(S.time) + DAY.period - S.time;
    let body = '';
    if (!WC?.active?.() && !(WC?.list || []).length) body = `<p class="pg-note">${esc(t('lt.buyer.locked'))}</p>`;
    else {
      const marked = (WC?.list || []).filter(W => W.sell && W.truck == null);
      let sum = 0;
      const li = marked.map(W => {
        const its = WC.itemsIn(W), q = WC.quote(W, its); sum += q.pay;
        const T = a.stations.trucks.find(T => T?.obj && WC.onBed(T).includes(W)), where = T ? t('lt.buyer.bed', { n: T.i + 1 }) : t('lt.buyer.hall');
        return `<li>${ic('crate')}<b>${esc(t(W.k === 'w' ? 'lt.buyer.w' : 'lt.buyer.a'))} · ${q.n}</b><span>${esc(t(q.full ? 'lt.buyer.fullS' : 'lt.buyer.partS'))} · ${pct(q.rate)} · ${esc(where)}</span><em>${money(q.pay)}</em></li>`;
      }).join('');
      const road = S.trucks.reduce((s, x) => s + (x.status === 'out' && x.sale ? x.sale.pay : 0), 0);
      body = (li ? `<ul>${li}</ul><p class="bsum">${esc(t('lt.buyer.sum', { n: Math.round(sum).toLocaleString(loc()) }))}</p>` : `<p class="pg-note">${esc(t('lt.buyer.none'))}</p>`)
        + (road ? `<p class="bsum road">${ic('truck')}${esc(t('lt.buyer.road', { n: Math.round(road).toLocaleString(loc()) }))}</p>` : '');
    }
    const st = S.stats.buyerSold ? `<p class="pg-note">${esc(t('lt.buyer.stats', { n: S.stats.buyerSold, m: Math.round(S.stats.buyerRevenue).toLocaleString(loc()) }))}</p>` : '';
    return `<section class="evlog buyer"><h4>${ic('coin')}${esc(t('lt.buyer.title'))}</h4><p class="bdesc">${esc(t('lt.buyer.desc'))}</p>
      <div class="brates">${rate('w')}${rate('a')}<span class="br full"><b>${esc(t('lt.buyer.full', { n: Math.round(BUYER.full * 100) }))}</b></span></div>
      <p class="bnext">${ic('clock')}${esc(t('lt.buyer.next', { t: clock(next) }))}</p>${body}${st}</section>`;
  }
  // Seitenansicht des Lkw je Typ (Standard / Schwerlast / gepanzert)
  truckGlyph(kind) {
    const body = kind === 'heavy' ? '<rect x="1" y="4" width="25" height="10" rx="1" fill="#8a7a55"/><path d="M5 4v10M9 4v10M13 4v10M17 4v10M21 4v10" stroke="#6b5e40" stroke-width=".8"/>'
      : kind === 'armor' ? '<path d="M2 5h20l2 2v7H2z" fill="#4d5641"/><path d="M4 8h18" stroke="#2f3624" stroke-width="1.2"/><circle cx="8" cy="10.5" r=".8" fill="#2f3624"/><circle cx="15" cy="10.5" r=".8" fill="#2f3624"/>'
      : '<rect x="3" y="5" width="19" height="9" rx="1" fill="#c8b38a"/><path d="M3 8h19" stroke="#a08c66" stroke-width=".8"/>';
    const w = kind === 'heavy' ? [5, 11, 20] : [7, 18];
    return `<svg class="tglyph" viewBox="0 0 40 20">${body}<path d="M${kind === 'heavy' ? 26 : 24} 7h7l4 4v3H${kind === 'heavy' ? 26 : 24}z" fill="${kind === 'armor' ? '#3e4535' : '#d9533b'}"/><rect x="${kind === 'heavy' ? 28 : 26}" y="8" width="4" height="3" fill="#9fc3da"/>
      ${[...w, 33].map(x => `<circle cx="${x}" cy="15.5" r="2.4" fill="#1b1e21" stroke="#5a6168" stroke-width=".8"/>`).join('')}</svg>`;
  }

  // ---------- d) Ausbau (Unterreiter je Kategorie) ----------
  tabUpgrades() {
    const a = this.app, t = a.t, eco = a.eco, L = eco.level(), tutUp = this.tut.id() === 'upgrade';
    const all = eco.upgradeList(), cat = UPGRADE_CATS.includes(this.upCat) ? this.upCat : 'hall';
    const sub = UPGRADE_CATS.map(c => {
      const us = all.filter(u => u.cat === c), own = us.filter(u => u.owned).length, n = us.filter(u => this.buyable(u)).length;
      return `<button class="${c === cat ? 'on' : ''}" data-act="upCat" data-c="${c}">${ic(CAT_IC[c])}<span>${esc(t('ui2.cat.' + c))}</span><small>${own}/${us.length}</small>${n ? `<sup>${n}</sup>` : ''}</button>`;
    }).join('');
    // Reihenfolge: kaufbar → gesperrt → eingebaut (sonst wie in data.js)
    const rank = u => u.owned ? 3 : this.buyable(u) ? 0 : !u.locked && u.needOk ? 1 : 2;
    const list = all.filter(u => u.cat === cat).map((u, i) => [u, i]).sort((x, y) => rank(x[0]) - rank(y[0]) || x[1] - y[1]).map(x => x[0]);
    const cards = list.map(u => {
      const afford = eco.S.money >= u.cost, sw = /^sw_/.test(u.id) || u.id === 'insurance';
      let btn = '';
      if (u.owned) btn = sw ? `<button class="btn ghost sm" data-act="gotoTab" data-tab="software">${ic('gear')}${esc(t('ui2.up.setup'))}</button>`
        : u.cat === 'lab' && u.id !== 'lawyer' ? `<button class="btn ghost sm" data-act="gotoTab" data-tab="lab">${ic('flask')}${esc(t('lu.toLab'))}</button>`
        : u.cat === 'shop' ? `<button class="btn ghost sm" data-act="gotoTab" data-tab="store">${ic('store')}${esc(t('lu.toStore'))}</button>` : '';
      else if (u.locked) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('lt.needLvl', { n: u.lvl }))}</button>`;
      else if (!u.needOk) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('lt.needUp', { name: u.missing.map(n => t('up.' + n)).join(', ') }))}</button>`;
      else btn = `<button class="btn hz${tutUp && afford ? ' pulse' : ''}" data-act="upgrade" data-id="${u.id}"${afford ? '' : ' disabled'}>${ic('wrench')}${esc(afford ? t('lt.buy') : t('lt.noMoney'))}</button>`;
      const req = u.need.length ? `<ul class="reqs">${u.need.map(n => `<li class="${u.missing.includes(n) ? 'miss' : 'ok'}">${ic(u.missing.includes(n) ? 'lock' : 'check')}${esc(t('up.' + n))}</li>`).join('')}</ul>` : '';
      const st = u.owned ? 'owned' : u.locked ? 'locked lvl' : !u.needOk ? 'locked' : afford ? 'ready' : 'poor';
      return `<article class="up c-${u.cat} ${st}" data-up="${u.id}"><header><span class="up-ic">${ic(sw ? 'chip' : CAT_IC[u.cat])}${u.owned ? `<i>${ic('check')}</i>` : ''}</span><b>${esc(t('up.' + u.id))}</b><span class="lv${u.locked ? ' bad' : ''}">${esc(t('hud.lvlShort', { n: u.lvl }))}</span></header>
        <p>${esc(t('upd.' + u.id))}</p>${req}
        <footer><span class="cost${!u.owned && !u.locked && u.needOk && !afford ? ' neg' : ''}">${money(u.cost)}</span>${btn}</footer>${u.owned && !sw && !btn ? `<div class="stamp">${esc(t('lt.owned'))}</div>` : ''}</article>`;
    });
    const own = all.filter(u => u.owned).length, now = all.filter(u => this.buyable(u)).length;
    return `<h3>${esc(t('lt.tab.upgrades'))}<small>${esc(t('lt.upSub', { n: L }))} · ${esc(t('ui2.up.sum', { a: own, b: all.length, n: now }))}</small></h3>
      <nav class="upcats">${sub}</nav><div class="ups">${cards.join('')}</div>`;
  }

  // ---------- Personal ----------
  // Wer gerade was tut (Figuren aus staff.js, sonst nur Rollen laut Wirtschaft)
  crew() {
    const a = this.app, t = a.t, eco = a.eco, strike = !!eco.S.strike || !eco.staffActive();
    const W = a.staff?.workers;
    const list = W ? W.map(w => ({ role: w.role, name: w.name, task: w.task, arg: w.taskArg, note: w.note }))
      : eco.staff().filter(s => s.n).map(s => ({ role: s.role, name: t('staff.role.' + s.role), task: 'idle' }));
    return list.map(w => {
      const st = strike ? 'strike' : !w.task || w.task === 'idle' ? 'pause' : 'work';
      let task = strike ? t('staff.task.strike') : w.note === 'noSlot' ? t('staff.task.noSlot') : t('staff.task.' + (w.task || 'idle'), { name: w.arg || '' });
      if (/^staff\.task\./.test(task)) task = t('ui2.stf.st.work');
      return { ...w, st, task, col: ROLE_COL[w.role] || '#c8b38a' };
    });
  }
  // Portrait im Figuren-Stil: Weste orange / Overall blau / Schürze grau / Jacke rot + Kappe
  portrait(role, cls = '') {
    const sk = role === 'clerk' ? '#b98463' : '#d9a67c', skD = role === 'clerk' ? '#9c6c4e' : '#c08d63', hair = { stocker: '#3b2a1e', fitter: '#7a4a24', packer: '#1f1d1b', trucker: '#4a3526', clerk: '#141210' }[role] || '#333';
    const shirt = { stocker: '#5a6168', fitter: '#2f5fa8', packer: '#4f5d4b', trucker: '#b8322a', clerk: '#2a2a30' }[role] || '#555';
    let over = '';
    if (role === 'stocker') over = '<path d="M13.6 60l1.2-14.6c.8-4.2 3.6-6.6 8.4-8L27 46v14z" fill="#f2701c"/><path d="M46.4 60l-1.2-14.6c-.8-4.2-3.6-6.6-8.4-8L33 46v14z" fill="#e0611a"/><path d="M14.2 50h12.8v2.6H14zM33 50h12.8l.2 2.6H33z" fill="#ece8da"/><path d="M14.6 55h12.4v1.6H14.5zM33 55h12.4l.1 1.6H33z" fill="#ece8da" opacity=".7"/>';
    if (role === 'fitter') over = '<path d="M20 44h20v16H20z" fill="#3a6cb8"/><path d="M22 37l1.5 7M38 37l-1.5 7" stroke="#22477e" stroke-width="2.4"/><circle cx="23.4" cy="45.4" r="1.2" fill="#d8d2c0"/><circle cx="36.6" cy="45.4" r="1.2" fill="#d8d2c0"/><path d="M26 48h8v6h-8z" fill="#2c5698"/><path d="M33 47l3-5" stroke="#9aa1a8" stroke-width="1.6"/><path d="M26.5 36.6l3.5 4 3.5-4" fill="#d8d2c0"/>';
    if (role === 'packer') over = '<path d="M19 45h22l3 15H16z" fill="#8a8f96"/><path d="M19 45h22v2.2H19z" fill="#6f747a"/><path d="M21.5 45l3.5-8M38.5 45l-3.5-8" stroke="#6f747a" stroke-width="1.8"/><path d="M24 50h12v5H24z" fill="#7a7f86"/><path d="M30 50v5" stroke="#6f747a"/>';
    if (role === 'clerk') over = '<path d="M24 37l6 9 6-9 3 2-9 21-9-21z" fill="#c0398a"/><path d="M30 46v14" stroke="#1a1a1e" stroke-width="1.2"/><path d="M12 60l2-12c1-4 4-7 9-9l3 21zM48 60l-2-12c-1-4-4-7-9-9l-3 21z" fill="#3a3a42"/><circle cx="36.5" cy="52" r="1.3" fill="#e7b21e"/>';
    if (role === 'trucker') over = '<path d="M30 39v21" stroke="#2a2a2a" stroke-width="1.3"/><path d="M22 37.4l8 6 8-6 2.6 2.6L30 47 19.4 40z" fill="#8f2620"/><path d="M15 52h7v3h-7zM38 52h7v3h-7z" fill="#8f2620"/>';
    const cap = role === 'trucker' ? '<path d="M20.6 16.4C21.4 9.6 25 7 30 7s8.6 2.6 9.4 9.4z" fill="#b8322a"/><path d="M20 16h20.5l4 2.4H20z" fill="#7d211b"/><circle cx="30" cy="11" r="1.6" fill="#ece4cf"/>'
      : `<path d="M21 19.5l.8-7.4L30 8l8.2 4.1.8 7.4-2.6-5L30 12.2l-6.4 2.3z" fill="${hair}"/>`;
    return `<svg class="pt ${cls}" viewBox="0 0 60 60"><rect width="60" height="60" fill="#121a1f"/><circle cx="30" cy="27" r="23" fill="#1c2830"/>
      <path d="M7 60l3.4-13.4C12.4 40.8 16 38 23 37h14c7 1 10.6 3.8 12.6 9.6L53 60z" fill="${shirt}"/><path d="M30 37h7c7 1 10.6 3.8 12.6 9.6L53 60H30z" fill="#000" opacity=".14"/>
      <path d="M26 29h8v9l-4 3-4-3z" fill="${skD}"/>${over}
      <path d="M21 19.5L23 12l7-3.4 7 3.4 2 7.5-1.6 8.2L30 33l-7.4-5.3z" fill="${sk}"/><path d="M30 8.6l7 3.4 2 7.5-1.6 8.2L30 33z" fill="${skD}"/>
      <path d="M24.4 21h3.2M32.4 21h3.2" stroke="#2a2420" stroke-width="1.6"/><path d="M27.6 27.6h4.8" stroke="#8a5a40" stroke-width="1.1"/>${cap}</svg>`;
  }
  tabStaff() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, st = eco.stats(), crew = this.crew();
    const strike = !!S.strike && eco.staffCount() > 0, wpm = eco.wagePerMin(), net = eco.perMinute(true), gross = eco.perMinute(false);
    const tiles = [[t('ui2.stf.count'), `${eco.staffCount()} / ${STAFF_IDS.reduce((s, r) => s + STAFF[r].max, 0)}`, ''], [t('ui2.stf.wages'), wpm ? '−' + money(wpm) : money(0), wpm ? 'neg' : ''],
      [t('ui2.stf.flow'), signed(net) + ' /min', net >= 0 ? 'pos' : 'neg', t('ui2.stf.flowHint')], [t('ui2.stf.gross'), money(gross) + ' /min', ''], [t('ui2.stf.paid'), money(st.wages || 0), '']];
    const cards = eco.staff().map(s => {
      const W = crew.filter(w => w.role === s.role), name = t('staff.role.' + s.role), on = s.n > 0, afford = S.money >= s.hire;
      let btn;
      if (on) btn = `<button class="btn ghost sm red-h" data-act="fire" data-role="${s.role}">${ic('x')}${esc(t('ui2.stf.fire'))}</button>`;
      else if (s.locked) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('lt.needLvl', { n: s.lvl }))}</button>`;
      else if (!s.needOk) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('err.need'))}</button>`;
      else btn = `<button class="btn hz" data-act="hire" data-role="${s.role}"${afford ? '' : ' disabled'}>${ic('user')}${esc(afford ? t('ui2.stf.hire') : t('lt.noMoney'))}</button>`;
      const stc = on ? (W[0]?.st || (strike ? 'strike' : 'pause')) : 'none';
      return `<article class="stf ${stc}${s.locked ? ' locked' : ''}" data-role="${s.role}" style="--c:${ROLE_COL[s.role]}">
        <div class="stf-pt">${this.portrait(s.role)}<span class="lv${s.locked ? ' bad' : ''}">${esc(t('hud.lvlShort', { n: s.lvl }))}</span></div>
        <div class="stf-m"><header><b>${esc(name)}</b>${on && W[0] ? `<small>${esc(W[0].name)}</small>` : ''}</header>
          <p>${esc(t('ui2.stf.d.' + s.role))}</p>
          <div class="stf-st" data-stst="${s.role}">${this.staffStatus(s.role, on, W[0], strike)}</div>
          ${s.role === 'fitter' ? (o => `<div class="stf-rule"><span>${esc(t('ui2.stf.ordersOnly'))}</span><button class="tgl${o ? ' on' : ''}" data-act="rule" data-rule="fitter" data-k="orders"><i></i><span>${esc(t(o ? 'ui2.sw.on' : 'ui2.sw.off'))}</span></button></div>`)(eco.rules().fitter?.orders !== false) : ''}
          <footer><div class="stf-c"><span><small>${esc(t('ui2.stf.hireCost'))}</small><b class="${!on && !afford && !s.locked ? 'neg' : ''}">${money(s.hire)}</b></span><span><small>${esc(t('ui2.stf.wage'))}</small><b>${esc(t('ui2.stf.perMin', { n: money(s.wage) }))}</b></span></div>${btn}</footer></div></article>`;
    }).join('');
    return `<h3>${esc(t('lt.tab.staff'))}<small>${esc(t('ui2.stf.sub'))}</small></h3>${strike ? `<div class="warnbar bad">${ic('warn')}${esc(t('ui2.stf.strikeBar'))}</div>` : ''}
      <div class="tiles stf-tiles">${tiles.map(([k, v, c, h]) => `<div class="tile ${c}"${h ? ` title="${esc(h)}"` : ''}><small>${esc(k)}</small><b>${esc(v)}</b></div>`).join('')}</div><div class="stfs">${cards}</div>`;
  }
  staffStatus(role, on, w, strike) {
    const t = this.app.t;
    if (!on) return `<i class="dot"></i><b>${esc(t('ui2.stf.st.none'))}</b>`;
    const st = w?.st || (strike ? 'strike' : 'pause');
    return `<i class="dot"></i><b>${esc(t('ui2.stf.st.' + st))}</b>${w ? `<span>${ic(st === 'pause' ? 'coffee' : st === 'strike' ? 'warn' : 'bolt')}${esc(w.task)}</span>` : ''}`;
  }
  // Status-Zeilen ohne Neuzeichnen der Knöpfe aktualisieren
  tickStaff() {
    const eco = this.app.eco, crew = this.crew(), strike = !!eco.S.strike && eco.staffCount() > 0;
    for (const el of this.el.querySelectorAll('[data-stst]')) {
      const role = el.dataset.stst, w = crew.find(x => x.role === role), html = this.staffStatus(role, eco.staffCount(role) > 0, w, strike);
      if (el.innerHTML !== html) el.innerHTML = html;
      const card = el.closest('.stf'); if (card && w) { card.classList.remove('work', 'pause', 'strike'); card.classList.add(w.st); }
    }
  }

  // ---------- Software (Regeln der sw_*-Ausbauten) ----------
  tabSoftware() {
    const a = this.app, t = a.t, eco = a.eco, R = eco.rules();
    const toggle = (rule, k, on) => `<button class="tgl${on ? ' on' : ''}" data-act="rule" data-rule="${rule}"${k ? ` data-k="${k}"` : ''}><i></i><span>${esc(t(on ? 'ui2.sw.on' : 'ui2.sw.off'))}</span></button>`;
    const range = (rule, k, min, max, step, v, label) => { const p = ((Math.min(max, v) - min) / (max - min) * 100).toFixed(1);
      return `<label class="sw-row"><span>${esc(label)}</span><input type="range" data-rule="${rule}" data-k="${k}" min="${min}" max="${max}" step="${step}" value="${Math.min(max, v)}" style="--p:${p}%"><output>${esc(this.ruleFmt(k, Math.min(max, v)))}</output></label>`; };
    const panel = (id, up, icn, rule, body) => {
      const has = eco.has(up), U = UPGRADES[up], act = has && eco.ruleActive(rule);
      const pill = has ? `<em class="pill ${act ? 'on' : ''}">${esc(t(act ? 'ui2.sw.active' : 'ui2.sw.off'))}</em>` : `<em class="pill lock">${ic('lock')}${esc(t('ui2.sw.locked'))}</em>`;
      const inner = has ? body() : `<div class="sw-lock">${ic('lock')}<p>${esc(t('ui2.sw.needUp', { name: t('up.' + up) }))}</p><div class="ac-meta"><span>${money(U.cost)}</span><span>${esc(t('hud.lvlShort', { n: U.lvl }))}</span></div>
        <button class="btn ghost sm" data-act="gotoTab" data-tab="upgrades" data-c="${U.cat}">${ic('wrench')}${esc(t('ui2.sw.toUp'))}</button></div>`;
      return `<section class="sw ${has ? '' : 'off'}${act ? ' act' : ''}" data-sw="${id}"><header>${ic(icn)}<b>${esc(t('ui2.sw.' + id))}</b>${pill}</header>${inner}</section>`;
    };
    // Auto-Losschicken
    const pDispatch = panel('dispatch', 'sw_dispatch', 'truck', 'autoDispatch', () => `<p class="pg-note">${esc(t('ui2.sw.dispatchD'))}</p>
      <div class="sw-row"><span>${esc(t('ui2.sw.dispatch'))}</span>${toggle('autoDispatch', 'on', R.autoDispatch.on)}</div>${range('autoDispatch', 'wait', 0, 300, 5, R.autoDispatch.wait, t('ui2.sw.wait'))}`);
    // Nachbestellen
    const pReorder = panel('reorder', 'sw_reorder', 'cycle', 'reorder', () => {
      const stock = a.automation?._stockAll?.() || a.zones?.stock?.() || {}, keys = Object.keys(R.reorder), groups = ['k', 'w', 'm', 'a', 'i'];
      const coming = k => eco.S.orders.reduce((s, o) => s + o.lines.reduce((x, l) => x + (l.key === k ? l.qty : 0), 0), 0);
      const free = eco.shopList().filter(x => !x.locked && !keys.includes(x.key));
      const opts = groups.map(g => { const L = free.filter(x => x.key[0] === g); return L.length ? `<optgroup label="${esc(t('lt.cat.' + g))}">${L.map(x => `<option value="${x.key}"${this.reoSel === x.key ? ' selected' : ''}>${esc(this.itemTitle(x.key))} · ${money(x.price)}</option>`).join('')}</optgroup>` : ''; }).join('');
      const rows = keys.map(k => {
        const n = stock[k] || 0, c = coming(k), min = R.reorder[k], lvl = n + c >= min ? 'ok' : n + c > 0 ? 'low' : 'out';
        return `<li class="${lvl}"><span class="it-ic">${this.glyph(k)}</span><span class="n"><b>${esc(this.itemTitle(k))}</b><small>${esc(t('ui2.sw.stock'))} <i>${n}</i>${c ? ` · ${esc(t('ui2.sw.coming'))} <i>${c}</i>` : ''}</small></span>
          <span class="bar"><i style="width:${Math.min(100, (n + c) / min * 100).toFixed(0)}%"></i></span>
          <span class="qty"><button class="q" data-act="reoStep" data-key="${k}" data-n="-1">${ic('minus')}</button><i title="${esc(t('ui2.sw.min'))}">${min}</i><button class="q" data-act="reoStep" data-key="${k}" data-n="1">${ic('plus')}</button><button class="q" data-act="reoStep" data-key="${k}" data-n="5">+5</button></span>
          <button class="iconbtn sm" data-act="reoDel" data-key="${k}" title="${esc(t('ui2.sw.remove'))}">${ic('trash')}</button></li>`;
      }).join('');
      return `<p class="pg-note">${esc(t('ui2.sw.reorderD'))}</p><div class="reo-add"><select id="reoSel"><option value="">${esc(t('ui2.sw.pick'))}</option>${opts}</select><button class="btn ghost sm" data-act="reoAdd">${ic('plus')}${esc(t('ui2.sw.add'))}</button></div>
        ${rows ? `<div class="reo-h"><span>${esc(t('ui2.sw.stock'))}</span><span>${esc(t('ui2.sw.min'))}</span></div><ul class="reo">${rows}</ul>` : `<div class="empty sm">${esc(t('ui2.sw.noRules'))}</div>`}`;
    });
    // Auto-Annehmen
    const pAccept = panel('accept', 'sw_accept', 'filter', 'accept', () => {
      const A = R.accept, L = eco.level(), dist = A.maxDist >= 999 ? DIST_MAX : A.maxDist;
      const regs = REGION_IDS.map(r => `<em class="chip${REGIONS[r].dist <= A.maxDist ? ' on' : ''}">${esc(t('region.' + r))}</em>`).join('');
      const cl = CLIENT_IDS.map(c => { const on = A.clients.includes(c); return `<button class="cl${on ? ' on' : ''}${CLIENTS[c].lvl > L ? ' dim' : ''}" data-act="ruleClient" data-c="${c}">${ic(on ? 'check' : 'plus')}${esc(t('client.' + c))}</button>`; }).join('');
      return `<p class="pg-note">${esc(t('ui2.sw.acceptD'))}</p><div class="sw-row"><span>${esc(t('ui2.sw.accept'))}</span>${toggle('accept', 'on', A.on)}</div>
        ${range('accept', 'minPay', 0, 10000, 100, A.minPay, t('ui2.sw.minPay'))}${range('accept', 'maxDist', 35, DIST_MAX, 5, dist, t('ui2.sw.maxDist'))}<div class="regs">${regs}</div>
        <div class="sw-sub"><span>${esc(t('ui2.sw.clients'))}</span><small>${esc(t('ui2.sw.allClients'))}</small></div><div class="cls">${cl}</div>`;
    });
    // Versicherung
    const pInsure = panel('insure', 'insurance', 'shield', 'insure', () => { const st = eco.stats();
      return `<p class="pg-note">${esc(t('ui2.sw.insureD', { p: Math.round(INSURE_PREMIUM * 100), r: Math.round(INSURE_REFUND * 100) }))}</p><div class="sw-row"><span>${esc(t('ui2.sw.insure'))}</span>${toggle('insure', '', R.insure)}</div>
        ${eco.armored() ? `<div class="tipbar">${ic('shield')}${esc(t('ui2.sw.armor'))}</div>` : ''}<div class="ac-meta"><span>${esc(t('ui2.sw.refunds'))} <b>${money(st.refunds || 0)}</b></span><span>${esc(t('ui2.sw.lost'))} <b>${st.lost || 0}</b></span></div>`; });
    return `<h3>${esc(t('lt.tab.software'))}<small>${esc(t('ui2.sw.sub'))}</small></h3><div class="sws"><div class="sw-col">${pDispatch}${pAccept}</div><div class="sw-col">${pReorder}${pInsure}</div></div>`;
  }

  // ---------- e) Bücher ----------
  tabBooks() {
    const a = this.app, t = a.t, S = a.eco.S, st = a.eco.stats();
    const tiles = [['earned', money(st.earned), 'pos'], ['spent', money(st.spent), 'neg'], ['profit', signed(st.earned - st.spent), st.earned >= st.spent ? 'pos' : 'neg'],
      ['delivered', st.delivered], ['contracts', st.contracts], ['built', st.built], ['modded', st.modded], ['ordered', st.ordered], ['time', hours(S.time)],
      ['wages', money(st.wages || 0), st.wages ? 'neg' : ''], ['lost', st.lost || 0, st.lost ? 'neg' : ''], ['refunds', money(st.refunds || 0), st.refunds ? 'pos' : '']];
    // Kontostand rückwärts aus den Buchungen
    const log = S.log.slice(-40); let bal = S.money; const pts = [bal];
    for (let i = log.length - 1; i >= 0; i--) { bal -= log[i].n; pts.unshift(bal); }
    const mx = Math.max(...pts, 1), mn = Math.min(...pts, 0), W = 300, Hh = 70;
    const P = pts.map((v, i) => [(i / Math.max(1, pts.length - 1)) * W, Hh - ((v - mn) / (mx - mn || 1)) * (Hh - 8) - 4]);
    const chart = `<svg class="chart" viewBox="0 0 ${W} ${Hh}" preserveAspectRatio="none"><path class="area" d="M0 ${Hh}L${P.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L')}L${W} ${Hh}Z"/><polyline points="${P.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/></svg>`;
    const why = w => { const [k, id] = String(w || '').split(':'); if (k === 'event' && id) { const e = t('why.ev.' + id); return e === 'why.ev.' + id ? t('why.event') : e; }
      const s = t('why.' + k); return (s === 'why.' + k ? (w || '—') : s) + (id ? ' · ' + (k === 'hire' ? t('staff.role.' + id) : k === 'style' ? (/^decor/.test(id) ? t('dec.k.' + id.replace(/^decor\w*\W/, '')) : t('sty.c.' + id.replace(/^[a-z]+\W/, ''))) : t('up.' + id)) : ''); };
    // Buchungen + Vorfälle unterwegs (Zoll, Panne, Überfall) nach Zeit gemischt
    const ent = [...S.log.map(e => ({ t: e.t, html: `<tr><td>${clock(e.t)}</td><td>${esc(why(e.why))}</td><td class="${e.n >= 0 ? 'pos' : 'neg'}">${signed(e.n)}</td></tr>` })),
      ...this.tripLog.map(e => ({ t: e.t, html: `<tr class="ev ${e.kind}"><td>${clock(e.t)}</td><td>${ic(HOLD_IC[e.kind] || 'warn')}${esc(this.evText(e))}</td><td class="${e.kind === 'robbery' ? 'neg lost' : ''}">${e.kind === 'robbery' ? `<s>${money(e.value)}</s>` : `+${e.delay} s`}</td></tr>` }))];
    const rows = ent.reverse().sort((x, y) => y.t - x.t).map(e => e.html).join('');
    return `${this.situHtml()}<div class="books"><section><h3>${esc(t('lt.stats'))}</h3><div class="tiles">${tiles.map(([k, v, c]) => `<div class="tile ${c || ''}"><small>${esc(t('stat.' + k))}</small><b>${esc(v)}</b></div>`).join('')}</div>
      <h3>${esc(t('lt.balance'))}<small>${money(S.money)}</small></h3>${chart}</section>
      <section><h3>${esc(t('lt.log'))}<small>${esc(t('lt.logSub'))}</small></h3>${rows ? `<table class="ledger"><thead><tr><th>${esc(t('lt.time'))}</th><th>${esc(t('lt.what'))}</th><th>${esc(t('lt.amount'))}</th></tr></thead><tbody>${rows}</tbody></table>` : `<div class="empty">${esc(t('lt.noLog'))}</div>`}</section></div>`;
  }

  // ---------- lab-ui: Labor ----------
  lockPanel(icn, title, text, cat) {
    const t = this.app.t, id = cat === 'lab' ? 'z_lab' : 'shop', U = UPGRADES[id];
    return `<div class="lk-panel">${ic(icn)}<div><h4>${esc(title)}</h4><p>${esc(text)}</p><div class="ac-meta"><span>${esc(t('up.' + id))}</span><span>${money(U.cost)}</span><span>${esc(t('hud.lvlShort', { n: U.lvl }))}</span></div>
      <button class="btn hz" data-act="gotoTab" data-tab="upgrades" data-c="${cat}">${ic('wrench')}${esc(t('lu.toUp'))}</button></div></div>`;
  }
  // Status einer Station aus app.lab.state(): {k (lu.st.*), p (0..1|null), q, sub, hot}
  labStatus(type, s) {
    const t = this.app.t;
    if (!s) return { k: 'idle', p: null };
    const R = LAB_RECIPES[type], needs = s.needs || (R?.in ? Object.fromEntries(Object.entries(R.in).map(([k, n]) => [k, n - (s.load?.[k] || 0)]).filter(x => x[1] > 0)) : {});
    const needTxt = () => Object.entries(needs).map(([k, n]) => `${n}× ${k === 'b:*' ? t('lu.anyBatch') : this.itemTitle(k)}`).join(', ');
    const loaded = Object.keys(s.load || {}).length > 0;
    if (type === 'stash') return { k: s.open ? 'open' : 'closed', p: null, sub: t('lu.stashN', { n: s.items || 0 }) };
    if (s.helper) return { k: 'ready', p: null, sub: t('lab.help.' + type) };
    if (type === 'dryrack') {
      const B = s.batches || [];
      if (!B.length) return { k: 'idle', p: null, sub: t('lu.dryN', { n: 0, cap: s.cap || 4 }) };
      const q = B.reduce((x, b) => x + (b.q || 0), 0) / B.length;
      return { k: 'dry', p: Math.min(...B.map(b => b.progress)), q, sub: t('lu.dryN', { n: B.length, cap: s.cap || 4 }), bars: B.map(b => b.progress) };
    }
    if (type === 'growbox' || type === 'shroom') {
      if (s.phase === 'grow') return { k: 'grow', p: s.progress, q: s.q, sub: t('lu.care', { a: s.care || 0, b: 4 }) + (s.careOpen ? ' · ' + t('lu.careNow') : ''), hot: !!s.careOpen };
      if (s.phase === 'ready') return { k: 'harvest', p: 1, q: s.q, hot: true };
    } else {
      if (s.phase === 'run') return { k: 'run', p: s.progress || 0, sub: s.auto ? t('staff.role.chemist') : s.mode === 'cut' ? t('lab.key.cut') : '' };
      if (type === 'packtable' && s.progress > 0) return { k: 'pack', p: s.progress };
    }
    if (loaded && !Object.keys(needs).length) return { k: 'ready', p: null, hot: true };
    if (loaded) return { k: 'loaded', p: null, sub: t('lu.needs', { list: needTxt() }) };
    return { k: 'idle', p: null, sub: Object.keys(needs).length ? t('lu.needs', { list: needTxt() }) : '' };
  }
  // Bestand an Labor-Waren (alles, was existiert: Halle, Labor, Versteck; nicht in versiegelten Kisten/weg)
  labStock() {
    const a = this.app, out = {}, safe = {};
    for (const it of a.items?.map?.values?.() || []) {
      if (!isLabKey(it.key) || it.state === 'gone') continue;
      out[it.key] = (out[it.key] || 0) + 1;
      if (it.state === 'free' && a.lab?.inStash?.(it.pose.p)) safe[it.key] = (safe[it.key] || 0) + 1;
    }
    return { out, safe };
  }
  tabLab() {
    const a = this.app, t = a.t, eco = a.eco;
    if (!eco.has('z_lab')) return `<h3>${esc(t('lt.tab.lab'))}<small>${esc(t('lu.lab.sub'))}</small></h3>${this.lockPanel('flask', t('lu.lab.lock'), t('lu.lab.lockD'), 'lab')}`;
    const LS = a.lab?.state?.() || { stations: [] }, used = new Set();
    let built = 0;
    const cards = LAB_UPS.map(([id, type, spot]) => {
      const own = eco.has(id); if (own) built++;
      let s = null;
      if (own) { s = LS.stations.find(x => !used.has(x) && x.type === type && (!spot || x.spot === spot)) || LS.stations.find(x => !used.has(x) && x.type === type) || null; if (s) used.add(s); }
      const U = UPGRADES[id];
      if (!own) return `<article class="lst none" data-st="${id}"><header><span class="lst-ic">${ic(ST_IC[type])}</span><b>${esc(t('up.' + id))}</b><em class="pill lock">${ic('lock')}${esc(t('lu.st.none'))}</em></header>
        <div class="ac-meta"><span>${money(U.cost)}</span><span>${esc(t('hud.lvlShort', { n: U.lvl }))}</span></div></article>`;
      const st = this.labStatus(type, s);
      const bar = st.bars ? `<div class="lst-bars">${st.bars.map(p => `<i><u style="width:${(p * 100).toFixed(0)}%"></u></i>`).join('')}</div>`
        : st.p != null ? `<div class="lst-bar"><i style="width:${(st.p * 100).toFixed(0)}%"></i><span>${Math.round(st.p * 100)} %</span></div>` : '';
      const q = st.q != null ? `<span class="lst-q${st.q >= (eco.primeQ?.() ?? PRIME_Q) ? ' prime' : ''}">${ic('star')}${esc(t('lu.q', { n: Math.round(st.q * 100) }))}</span>` : '';
      return `<article class="lst s-${st.k}${st.hot ? ' hot' : ''}" data-st="${id}" data-k="${st.k}"><header><span class="lst-ic">${ic(ST_IC[type])}</span><b>${esc(t('up.' + id))}</b><em class="pill">${esc(t('lu.st.' + st.k))}</em></header>
        ${bar}<div class="lst-sub">${st.sub ? `<span>${esc(st.sub)}</span>` : ''}${q}</div></article>`;
    }).join('');
    // Rezeptkarten (nur Spielinfo)
    const chip = (k, n) => `<span class="rc-it">${k === 'b:*' ? `<span class="it-ic">${this.labGlyph(kindOf('b:ice'))}</span>` : `<span class="it-ic">${this.glyph(k)}</span>`}<b>${n}×</b><small>${esc(k === 'b:*' ? t('lu.anyBatch') : k === 'd:*' ? t('lu.anyWare') : this.itemTitle(k))}</small></span>`;
    const recipes = ['growbox', 'reactor', 'press', 'packtable', ...(eco.has('z_lab2') ? ['extractor', 'shroom', 'mixer'] : [])].map(stn => {
      const r = eco.labRecipe ? eco.labRecipe(stn) : LAB_RECIPES[stn]; if (!r) return '';
      const outN = stn === 'growbox' || stn === 'shroom' ? r.yield || 1 : stn === 'packtable' ? (eco.packYield?.() || r.yield) : 1;
      const out = stn === 'packtable' ? `<span class="rc-it"><span class="it-ic">${this.glyph('d:ice')}</span><b>${outN}×</b><small>${esc(t('lu.anyWare'))}</small></span>` : chip(r.out, outN);
      const ck = eco.has('climate') ? .75 : 1, dur = stn === 'growbox' ? `${t('lu.sec', { n: Math.round(r.dur * ck) })} + ${t('lu.sec', { n: Math.round((LAB_RECIPES.dryrack?.dur || 60) * ck) })}` : t('lu.sec', { n: stn === 'shroom' ? Math.round(r.dur * ck) : r.dur });
      return `<article class="rc"><header>${ic(ST_IC[stn])}<b>${esc(t('lab.st.' + stn))}</b>${r.via ? `<small>${esc(t('lu.via', { name: t('lab.st.' + r.via) }))}</small>` : ''}</header>
        <div class="rc-flow">${Object.entries(r.in).map(([k, n]) => chip(k, n)).join('<i class="plus">+</i>')}<i class="arr">→</i>${out}</div>
        <div class="ac-meta"><span>${ic('clock')}${esc(dur)}</span><span>${esc(t('lu.yield', { n: outN }))}</span>${stn !== 'growbox' && stn !== 'shroom' && stn !== 'packtable' ? `<span>${esc(t('lab.mini.' + stn))}</span>` : ''}${stn === 'packtable' ? `<span>${esc(t('lu.prime', { n: Math.round((eco.primeQ?.() ?? PRIME_Q) * 100) }))}</span>` : ''}</div>${stn === 'mixer' && r.alt?.cut ? `<div class="rc-flow">${Object.entries(r.alt.cut.in).map(([k, n]) => chip(k, n)).join('<i class="plus">+</i>')}<i class="arr">→</i>${chip('b:*', r.alt.cut.yield || 2)}</div>` : ''}</article>`;
    }).join('');
    // Bestand
    const { out, safe } = this.labStock();
    const grp = g => { const ks = Object.keys(out).filter(k => k[0] === g).sort();
      return `<div class="ls-g"><h5>${esc(t('lu.g.' + g))}</h5>${ks.length ? `<ul>${ks.map(k => `<li><span class="it-ic">${this.glyph(k)}</span><span class="n">${esc(this.itemTitle(k))}${safe[k] ? `<small>${ic('hatch')}${esc(t('lu.inStash', { n: safe[k] }))}</small>` : ''}</span><b>${out[k]}</b></li>`).join('')}</ul>` : `<div class="empty sm">${esc(t('lu.noStock'))}</div>`}</div>`; };
    this.app.icons?.warm?.(Object.keys(out), () => {});
    return `<h3>${esc(t('lt.tab.lab'))}<small>${esc(t('lu.lab.sub'))}</small></h3>
      <div class="lab"><section><h4 class="sec">${ic('flask')}${esc(t('lu.stations'))}<small>${esc(t('lu.stationsSub', { n: built, of: LAB_UPS.length }))}</small></h4><div class="lsts">${cards}</div>
        <h4 class="sec">${ic('crate')}${esc(t('lu.stock'))}<small>${esc(t('lu.stockSub'))}</small><button class="btn ghost sm" data-act="labOrder">${ic('cart')}${esc(t('lu.order'))}</button></h4><div class="lstock">${['i', 'b', 'd'].map(grp).join('')}</div></section>
        <section><h4 class="sec">${ic('doc')}${esc(t('lu.recipes'))}<small>${esc(t('lu.recipesSub'))}</small></h4><div class="rcs">${recipes}</div></section></div>`;
  }

  // ---------- lab-ui: Hinterhofladen ----------
  storeToday() {
    const S = this.app.eco.S, day = dayAt(S.time), v = this.app.eco.shopToday?.();
    if (v != null) return v;   // Tageszähler der Wirtschaft (das Logbuch hält nur 50 Einträge → nach dem Laden/bei vielen Verkäufen zu wenig)
    if (!this.rev || this.rev.day !== day) { const t0 = dayStartAt(S.time); this.rev = { day, base: (S.shop?.revenue || 0) - S.log.filter(e => e.why === 'shop' && e.t >= t0).reduce((x, e) => x + e.n, 0) }; }
    return Math.max(0, (S.shop?.revenue || 0) - this.rev.base);
  }
  tabStore() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S;
    if (!eco.has('shop')) return `<h3>${esc(t('lt.tab.store'))}<small>${esc(t('lu.store.sub'))}</small></h3>${this.lockPanel('store', t('lu.store.lock'), t('lu.store.lockD'), 'shop')}`;
    const SS = a.shop?.state?.() || { customers: [], stock: [], rate: eco.customerRate?.() || 0 };
    const stock = Object.fromEntries((SS.stock || []).map(x => [x.key, x.n])), st = eco.stats();
    const rate = (SS.rate ?? eco.customerRate({ stockKinds: Object.keys(stock) })) * 60, rep = eco.streetRep();
    const tiles = [[t('lu.store.rep'), `${Math.round(rep)} / 100`, '', `<i class="rep" style="width:${rep}%"></i>`], [t('lu.store.today'), money(this.storeToday()), 'pos'],
      [t('lu.store.total'), money(S.shop?.revenue || 0), ''], [t('lu.store.rate'), '≈ ' + Math.round(rate), ''], [t('lu.store.sold'), String(S.shop?.sales || 0), ''], [t('lu.store.missed'), String((st.shopMissed || 0) + (st.shopRefused || 0)), st.shopMissed ? 'neg' : '']];
    // Preisregler je verkaufbarer Ware, gruppiert
    const kinds = eco.shopKinds(), groups = [['d', kinds.filter(k => k[0] === 'd')], ['w', kinds.filter(k => k[0] === 'w')], ['a', kinds.filter(k => k[0] === 'a')]];
    const row = k => { const f = eco.shopFactor(k), base = eco.shopBase(k), p = ((f - SHOP.priceMin) / (SHOP.priceMax - SHOP.priceMin) * 100).toFixed(1), n = stock[k] || 0;
      return `<li class="sp-row${n ? '' : ' nost'}" data-key="${k}"><span class="it-ic">${this.glyph(k)}</span><span class="n"><b>${esc(this.itemTitle(k))}</b><small>${esc(t('lu.store.base', { n: money(base) }))} · ${esc(n ? t('lu.store.inStock', { n }) : t('lu.store.noStock'))}</small></span>
        <input type="range" data-sp="${k}" min="${SHOP.priceMin}" max="${SHOP.priceMax}" step="${SHOP.priceStep}" value="${f}" style="--p:${p}%"><output class="${f > 1.001 ? 'pu' : f < .999 ? 'pd' : ''}">${Math.round(f * 100)} %</output>
        <span class="sp-unit"><b>${money(eco.shopPrice(k))}</b><small>${esc(t('lu.store.each'))}</small></span></li>`; };
    const prices = groups.filter(g => g[1].length).map(([g, ks]) => `<li class="sp-g">${esc(t('lu.store.g.' + g))}</li>${ks.map(row).join('')}`).join('');
    this.app.icons?.warm?.(kinds, () => {});
    // Kundschaft
    const cs = (SS.customers || []).filter(c => c.st !== 'leave').concat((SS.customers || []).filter(c => c.st === 'leave'));
    const queue = cs.map(c => `<li class="cu ${c.st}${c.mood ? ' ' + c.mood : ''}"><span class="it-ic">${this.glyph(c.want)}</span><span class="n"><b>${c.qty - (c.got || 0)}× ${esc(this.itemTitle(c.want))}</b><small>${esc(t('lu.store.c.' + c.st))} · ${money(eco.shopPrice(c.want))}</small></span>
      ${c.st !== 'leave' ? `<span class="pat"><i style="width:${Math.max(0, Math.min(1, c.patience)) * 100}%"></i></span>` : `<em>${c.mood === 'angry' ? '✗' : '✓'}</em>`}</li>`).join('');
    const hasClerk = eco.staffCount('clerk') > 0, strike = hasClerk && !eco.staffActive(), busy = !!a.shop?.clerk?.job;
    const clerk = `<div class="clerk ${hasClerk ? (strike ? 'strike' : busy ? 'work' : 'pause') : 'none'}">${this.portrait('clerk', 'mini')}<div><b>${esc(t('lu.store.clerk'))}</b><span>${esc(!hasClerk ? t('lu.store.clerkOff') : strike ? t('lu.store.clerkStrike') : busy ? t('lu.store.clerkBusy') : t('lu.store.clerkOn'))}</span></div>
      ${hasClerk ? '' : `<button class="btn ghost sm" data-act="gotoTab" data-tab="staff">${ic('user')}${esc(t('lu.store.toStaff'))}</button>`}</div>`;
    const h = eco.hour();
    return `<h3>${esc(t('lt.tab.store'))}<small>${esc(t('lu.store.sub'))}</small></h3>
      <div class="tiles st-tiles">${tiles.map(([k, v, c, x]) => `<div class="tile ${c}"><small>${esc(k)}</small><b>${esc(v)}</b>${x || ''}</div>`).join('')}</div>
      <div class="store"><section><h4 class="sec">${ic('coin')}${esc(t('lu.store.prices'))}<small>${esc(t('lu.store.pricesSub'))}</small></h4>
        <div class="tipbar">${ic('star')}${esc(t('lu.store.hint'))}</div><div class="sp-h"><span>${esc(t('lu.store.more'))}</span><span>${esc(t('lu.store.profit'))}</span></div><ul class="sps">${prices}</ul></section>
        <section><h4 class="sec">${ic('user')}${esc(t('lu.store.queue'))}<small>${esc(t('lu.store.queueSub', { n: Math.round(rate) }))}</small></h4>${clerk}
          ${queue ? `<ul class="cus">${queue}</ul>` : `<div class="empty sm">${esc(t('lu.store.noQueue'))}</div>`}
          <p class="pg-note">${ic('clock')} ${String(Math.floor(h)).padStart(2, '0')}:${String(Math.floor((h % 1) * 6) * 10).padStart(2, '0')} · ${esc(t('lu.store.evening'))}${eco.has('shop_neon') ? ' · ' + esc(t('up.shop_neon')) + ' ✓' : ''}</p></section></div>`;
  }

  // ---------- lab-ui: Lage (Hitze, Bestechung, Kosten) – oben im Reiter Bücher ----------
  situHtml() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, st = eco.stats();
    if (!eco.heat) return '';
    const heat = eco.heat(), lv = heat >= HEAT.raid ? 'hot' : heat >= HEAT.warn ? 'warm' : 'calm', cost = eco.bribeCost(), drop = Math.round(Math.min(heat, HEAT.bribe.drop));
    this.sampleHeat();
    const H = this.heatHist.length ? this.heatHist : [{ t: S.time, v: heat }], W = 300, Hh = 64, t0 = S.time - 600;
    const P = H.map(p => [Math.max(0, (p.t - t0) / 600) * W, Hh - p.v / HEAT.max * (Hh - 4) - 2]);
    if (P.length === 1) P.unshift([0, P[0][1]]);
    const yl = v => (Hh - v / HEAT.max * (Hh - 4) - 2).toFixed(1);
    const spark = `<svg class="hchart" viewBox="0 0 ${W} ${Hh}" preserveAspectRatio="none"><rect class="z2" x="0" y="0" width="${W}" height="${yl(HEAT.raid)}"/><rect class="z1" x="0" y="${yl(HEAT.raid)}" width="${W}" height="${(yl(HEAT.warn) - yl(HEAT.raid)).toFixed(1)}"/>
      <path class="area" d="M${P[0][0].toFixed(1)} ${Hh}L${P.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L')}L${P[P.length - 1][0].toFixed(1)} ${Hh}Z"/><polyline points="${P.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/></svg>`;
    const canBribe = heat > .5 && S.money >= cost;
    const heatCard = `<section class="situ-c heat ${lv}"><header>${ic('flame')}<b>${esc(t('lu.hud.heat'))}</b><em class="pill">${esc(t('lu.heat.' + lv))}</em></header>
      <div class="hg"><b>${Math.round(heat)}</b><div class="hg-bar"><i style="width:${(heat / HEAT.max * 100).toFixed(1)}%"></i><u style="left:${HEAT.warn}%"></u><u style="left:${HEAT.raid}%"></u></div></div>
      <p class="pg-note">${esc(t('lu.heat.why'))}</p><div class="hc-h"><small>${esc(t('lu.heat.hist'))}</small></div>${spark}
      <div class="bribe"><button class="btn ${canBribe ? 'hz' : 'ghost'}" data-act="bribe"${canBribe ? '' : ' disabled'}>${ic('coin')}${esc(t('lu.bribe'))}</button><span>${esc(heat > .5 ? t('lu.bribeD', { cost: money(cost), n: drop }) : t('lu.noHeat'))}</span></div>
      <div class="tipbar${eco.has('lawyer') ? '' : ' off'}">${ic(eco.has('lawyer') ? 'check' : 'doc')}${esc(t(eco.has('lawyer') ? 'lu.lawyerOn' : 'lu.lawyerOff'))}</div>
      <div class="ac-meta"><span>${esc(t('lu.h.bribes'))} <b>${money(st.bribes || 0)}</b></span><span>${esc(t('lu.h.fines'))} <b>${money(st.fines || 0)}</b></span><span>${esc(t('lu.h.raids'))} <b>${st.raids || 0}</b></span><span>${esc(t('lu.h.seized'))} <b>${money(st.seized || 0)}</b></span></div></section>`;
    const C = Object.fromEntries(Object.entries(eco.costBreakdown()).map(([k, v]) => [k, v / 60])), mx = Math.max(1, C.rent, C.power, C.wages);   // je Minute (wie Lohn im HUD; „je Spielstunde“ war falsch: Uhr-Stunde = 50 s)
    const crow = (k, v) => `<li><span>${esc(t('lu.cost.' + k))}</span><i><u style="width:${(v / mx * 100).toFixed(0)}%"></u></i><b>${v ? '−' + money(v) : money(0)}</b></li>`;
    const costCard = `<section class="situ-c costs"><header>${ic('bolt')}<b>${esc(t('lu.cost.title'))}</b><small>${esc(t('lu.cost.sub'))}</small></header>
      ${C.total ? `<ul class="cl">${crow('rent', C.rent)}${crow('power', C.power)}${crow('wages', C.wages)}</ul><div class="ct"><span>${esc(t('lu.cost.total'))}</span><b>−${money(C.total)} /min</b></div>` : `<div class="empty sm">${esc(t('lu.cost.none'))}</div>`}
      ${C.rent + C.power ? `<p class="pg-note">${ic('clock')} ${esc(t('lu.cost.next', { t: clock((S.costs?.at || 0) - S.time) }))}</p>` : ''}
      <p class="pg-note">${esc(t('lu.cost.paid', { a: money(st.rent || 0), b: money(st.power || 0) }))}</p></section>`;
    return `<h3>${esc(t('lu.heat.title'))}<small>${esc(t('lu.heat.sub'))}</small></h3><div class="situ">${heatCard}${costCard}</div>`;
  }

  // =====================================================================
  // pro Bild
  // =====================================================================
  update(dt) {
    const a = this.app;
    if (this.mode === 'menu' && a.camera && a.cine?.menuCam(dt)) { /* Kamerafahrten im Titelmenü (cine.js) */ }
    else if (this.mode === 'menu' && a.camera) {
      // langsam kreisende Kamera (nur im Titelmenü)
      this.orbitA += dt * .045;
      const c = a.camera, r = this.orbitA;
      c.position.set(Math.cos(r) * 10.5, 3.4 + Math.sin(r * .7) * .3, Math.sin(r) * 6.8);
      c.lookAt(Math.cos(r + 1.9) * 3, 1.1, Math.sin(r + 1.9) * 2);
    }
    if (a.started && a.eco && !a.coop?.guest) this.tut.update(dt);
    if (this.el.dataset.mode !== this.mode) this.el.dataset.mode = this.mode;
    if (this.mode === 'play' || this.mode === 'laptop') this.updateHud(dt);
    if (this.mode === 'laptop') this.tickLaptop(dt);
  }
}
void CLASSES;
