// Oberfläche: Ladebild, Titel- und Pausemenü, HUD, Laptop „CALIBER OS“, eigene Bestätigungsfenster, Meldungen.
// Schnittstelle (main.js): new UI(app) · bootProgress(p) · ready() · update(dt) · toast(text, kind) · openLaptop() · fatal(err) · play() · mode
// mode: 'boot' | 'menu' | 'play' | 'laptop' | 'pause'. Kein Pointer Lock (headless) → bleibt im Spiel; nur ein verlorener Lock (Esc) öffnet die Pause.
import { WEAPONS, MODS, AMMO, MOD_IDS, CLASSES, REGIONS, REGION_IDS, HOME, UPGRADES, LEVELS, kindOf, fitsMod } from './data.js';
import * as SAVE from './save.js';
import { itemName, lineName } from './interact.js';
import { Tutorial } from './tutorial.js';
import { getLang } from './i18n.js';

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

// Strich-Symbole (24er Raster)
const IC = {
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
};
const ic = (n, c = '') => `<svg class="ic ${c}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${IC[n] || ''}</svg>`;
// Maus-Symbol mit hervorgehobener Taste
const mouse = s => `<svg class="mouse" viewBox="0 0 16 22"><rect x="1.5" y="1.5" width="13" height="19" rx="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 1.5V9M1.5 9h13" stroke="currentColor" stroke-width="1.3"/><path d="${s === 'L' ? 'M7.3 2.3V8.3H2.3A5.6 5.6 0 0 1 7.3 2.3Z' : 'M8.7 2.3V8.3H13.7A5.6 5.6 0 0 0 8.7 2.3Z'}" fill="#e7b21e"/></svg>`;
const cap = k => k === 'LMB' ? mouse('L') : k === 'RMB' ? mouse('R') : `<kbd${k.length > 1 ? ' class="w"' : ''}>${esc(k)}</kbd>`;

export class UI {
  constructor(app) {
    this.app = app; this.mode = 'boot'; this.page = null; this.tab = 'contracts';
    this.cart = {}; this.shopCat = 'k'; this.shopQ = ''; this.shopSel = null; this.lockedOnce = false; this.locked = false;
    this.moneyShown = null; this.moneyTarget = null; this.hudT = 0; this.ltT = 0; this.orbitA = 0; this.pauseAt = 0; this.cache = {};
    this.el = document.getElementById('ui');
    this.el.innerHTML = `
      <div id="boot"><div class="boot-in"><div class="logo big"><span>CRATE</span><em>&amp;</em><span>CALIBER</span></div>
        <div class="boot-bar"><i></i></div><div class="boot-txt"></div></div></div>
      <div id="menu" hidden><div class="menu-shade"></div><aside class="menu-side"></aside><section class="menu-page" hidden></section><div class="menu-foot"></div></div>
      <div id="hud" hidden>
        <div class="hud-tl"><div class="h-money"><small></small><b>$0</b><em></em></div>
          <div class="h-rep"><span class="h-lvl">1</span><div class="h-rep-r"><small></small><div class="h-bar"><i></i></div></div></div></div>
        <div class="h-obj" hidden></div>
        <div class="h-side"></div>
        <div class="cross"><i></i><i></i><i></i><i></i><b></b></div>
        <div class="h-prompt"></div>
        <div class="h-hand"></div>
        <div class="h-lock" hidden></div>
      </div>
      <div id="laptop" hidden><div class="lt-frame"><div class="lt-screen">
        <header class="lt-top"><div class="lt-logo">CALIBER<b>OS</b></div><nav class="lt-tabs"></nav><div class="lt-stat"></div>
          <button class="lt-x" data-act="ltClose">${ic('x')}<span>ESC</span></button></header>
        <main class="lt-body"></main><div class="lt-scan"></div></div></div></div>
      <div id="modal" hidden></div>
      <div id="toasts"></div>
      <input type="file" id="fileIn" accept=".json,application/json" hidden>`;
    this.$ = sel => $(this.el, sel);
    this.tut = new Tutorial(app, this);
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
  showMenu() {
    this.mode = 'menu'; this.page = null; this.app.pause(true);
    this.$('#hud').hidden = true; this.$('#laptop').hidden = true;
    const m = this.$('#menu'); m.hidden = false; m.classList.remove('pause');
    if (this.app.interact) this.app.interact.view.visible = false;
    const c = this.app.camera; this.orbitA = Math.atan2(c.position.z, c.position.x) || 0;
    this.renderMenu(); this.app.audio?.mood?.('menu');
  }
  play() {
    const a = this.app;
    this.mode = 'play'; this.page = null;
    this.$('#menu').hidden = true; this.$('#laptop').hidden = true; this.$('#hud').hidden = false; this.closeModal(false);
    if (a.player) { a.player.enabled = true; a.player.keys = {}; }
    if (a.interact) a.interact.view.visible = true;
    a.pause(false); a.started = true; a.player?.lock();
    document.activeElement?.blur?.(); this.hudT = 99; this.app.audio?.mood?.('play');
  }
  openPause() {
    if (this.mode === 'pause' || this.mode === 'menu' || this.mode === 'boot') return;
    this.mode = 'pause'; this.page = null; this.pauseAt = performance.now();
    this.app.pause(true); this.$('#laptop').hidden = true;
    const m = this.$('#menu'); m.hidden = false; m.classList.add('pause');
    this.renderMenu(); this.app.audio?.play('ui_click');
  }
  openLaptop() {
    if (this.mode !== 'play' && this.mode !== 'laptop') return;
    const a = this.app; this.mode = 'laptop';
    if (a.player) { a.player.enabled = false; a.player.keys = {}; }
    a.player?.unlock();
    const want = this.tut.tab(); if (want) this.tab = want;
    this.$('#laptop').hidden = false; this.$('#laptop').classList.remove('in'); void this.$('#laptop').offsetWidth; this.$('#laptop').classList.add('in');
    this.renderLaptop(); a.audio?.play('ui_ok'); a.events('laptop');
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
    switch (a) {
      // Menü
      case 'continue': { const s = SAVE.last() && app.hasSave(SAVE.last()) ? SAVE.last() : 'auto'; if (app.load(s)) this.play(); else this.toast(t('load.fail'), 'bad'); break; }
      case 'new': {
        if (this.anySave() && !await this.confirm({ title: t('conf.newTitle'), text: t('conf.newText'), ok: t('menu.new'), danger: true })) return;
        app.newGame(); this.play(); break;
      }
      case 'page': this.setPage(ds.p); break;
      case 'resume': this.play(); break;
      case 'mainmenu': {
        if (!await this.confirm({ title: t('conf.menuTitle'), text: t('conf.menuText'), ok: t('menu.mainmenu') })) return;
        app.save('auto'); this.showMenu(); break;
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
      case 'lang': app.setLang(ds.v); app.settings.lang = ds.v; SAVE.saveSettings(app.settings); this.relabel(); break;
      // Laptop
      case 'ltClose': this.closeLaptop(); break;
      case 'tab': this.tab = ds.tab; app.audio?.play('ui_click'); this.renderLaptop(); break;
      case 'accept': {
        const r = app.acceptOffer(+ds.id);
        if (r.ok) this.toast(t('lt.accepted', { n: cid3(r.contract.id) }), 'good');
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'cancelC': {
        if (!await this.confirm({ title: t('conf.cancelTitle'), text: t('conf.cancelText', { n: cid3(+ds.id) }), ok: t('lt.cancel'), danger: true })) return;
        const r = app.cancelContract(+ds.id);
        this.toast(r.ok ? t('lt.cancelled') : this.err(r.err), r.ok ? '' : 'bad'); this.renderLaptop(); break;
      }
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
        const r = app.order(this.cart);
        if (r.ok) { this.cart = {}; this.toast(t('lt.ordered', { n: clock(r.order.at - app.eco.S.time) }), 'money'); }
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'dispatch': {
        const r = app.dispatchTruck(+ds.i);
        if (r.ok) { this.toast(t('toast.dispatched', { n: r.n }), 'good'); app.events('dispatched', { via: 'laptop' }); }
        else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
        this.renderLaptop(); break;
      }
      case 'upgrade': {
        const r = app.buyUpgrade(ds.id);
        if (r.ok) this.toast(t('lt.upBought', { name: t('up.' + ds.id) }), 'level'); else { this.toast(this.err(r.err), 'bad'); app.audio?.play('deny'); }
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
  }
  async importFile(f) {
    if (!f) return;
    const ok = await this.app.importSave(f);
    if (ok) { this.toast(this.app.t('load.imported'), 'good'); this.play(); } else this.toast(this.app.t('load.importFail'), 'bad');
  }
  anySave() { return SAVE.SLOTS.some(s => this.app.hasSave(s)); }
  slotName(s) { return s === 'auto' ? this.app.t('slot.auto') : this.app.t('slot.n', { n: s }); }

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
    const icn = { good: 'check', bad: 'warn', money: 'cart', level: 'star', info: 'clock' }[kind] || 'doc';
    const d = document.createElement('div'); d.className = 'toast ' + kind; d.innerHTML = `${ic(icn)}<span>${esc(text)}</span>`;
    box.appendChild(d);
    while (box.children.length > 5) box.firstChild.remove();
    setTimeout(() => { d.classList.add('out'); setTimeout(() => d.remove(), 400); }, kind === 'level' ? 4800 : 3600);
  }

  // ---------- Ereignisse ----------
  onEvent(name, d) {
    if (name === 'newGame' || name === 'loaded') { this.moneyTarget = null; this.moneyShown = null; this.cart = {}; this.hudT = 99; }
    if (name === 'levelUp') { const b = this.$('.h-lvl'); if (b) { b.classList.remove('up'); void b.offsetWidth; b.classList.add('up'); } }
    void d;
  }

  // ---------- Sprache ----------
  applyLangDom() {
    const t = this.app.t; document.documentElement.lang = getLang();
    this.$('.h-money small').textContent = t('hud.account');
    this.$('.h-lock').textContent = t('hud.lockHint');
  }
  relabel() {
    this.applyLangDom(); this.cache = {}; this.hudT = 99;
    if (this.mode === 'menu' || this.mode === 'pause') this.renderMenu();
    if (this.mode === 'laptop') this.renderLaptop();
  }

  // =====================================================================
  // Menü (Titel und Pause)
  // =====================================================================
  renderMenu() {
    const t = this.app.t, pause = this.mode === 'pause', side = this.$('.menu-side');
    const items = [];
    if (pause) {
      items.push(['resume', t('menu.resume'), '', 'play']);
      items.push(['page:save', t('menu.save'), '', 'save']);
      items.push(['page:load', t('menu.load'), '', 'folder']);
      items.push(['page:settings', t('menu.settings'), '', 'gear']);
      items.push(['page:manual', t('menu.manual'), '', 'book']);
      if (this.tut.active()) items.push(['skipTut', t('tut.skip'), '', 'x']);
      items.push(['mainmenu', t('menu.mainmenu'), '', 'power']);
    } else {
      const ls = SAVE.last(), slot = ls && this.app.hasSave(ls) ? ls : this.app.hasSave('auto') ? 'auto' : null;
      if (slot) { const i = SAVE.info(slot); items.push(['continue', t('menu.continue'), `${this.slotName(slot)} · ${money(i.money)} · ${t('hud.lvlShort', { n: lvlOf(i.xp) })}`, 'play']); }
      items.push(['new', t('menu.new'), slot ? '' : t('menu.newSub'), 'crate']);
      items.push(['page:load', t('menu.load'), '', 'folder']);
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
    box.hidden = !p; this.$('#menu').classList.toggle('paged', !!p); if (!p) { box.innerHTML = ''; return; }
    const title = { load: t('menu.load'), save: t('menu.save'), settings: t('menu.settings'), manual: t('menu.manual') }[p];
    let body = '';
    if (p === 'load' || p === 'save') body = this.pageSlots(p);
    else if (p === 'settings') body = this.pageSettings();
    else if (p === 'manual') body = this.pageManual();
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
      return `<div class="slot${i ? '' : ' free'}"><div class="slot-tag">${s === 'auto' ? 'A' : s}</div><div class="slot-main"><b>${esc(this.slotName(s))}</b>${info}</div><div class="slot-btns">${btns}</div></div>`;
    }).join('');
    const foot = save
      ? `<button class="btn ghost" data-act="exportCur">${ic('down')}${esc(t('load.exportCur'))}</button>`
      : `<button class="btn ghost" data-act="import">${ic('up')}${esc(t('load.import'))}</button>${this.mode === 'pause' ? `<button class="btn ghost" data-act="exportCur">${ic('down')}${esc(t('load.exportCur'))}</button>` : ''}`;
    return `<p class="pg-note">${esc(save ? t('load.saveNote') : t('load.loadNote'))}</p><div class="slots">${rows}</div><div class="pg-foot">${foot}</div>`;
  }
  setFmt(k, v) { return k === 'fov' ? Math.round(v) + '°' : k === 'sens' ? v.toFixed(2) + '×' : Math.round(v * 100) + ' %'; }
  pageSettings() {
    const t = this.app.t, s = this.app.settings;
    const row = (k, label, min, max, step) => `<label class="set-row"><span>${esc(label)}</span><input type="range" data-set="${k}" min="${min}" max="${max}" step="${step}" value="${s[k]}" style="--p:${((s[k] - min) / (max - min) * 100).toFixed(1)}%"><output>${this.setFmt(k, +s[k])}</output></label>`;
    const seg = (act, cur, opts) => `<div class="seg">${opts.map(([v, l]) => `<button class="${cur === v ? 'on' : ''}" data-act="${act}" data-v="${v}">${esc(l)}</button>`).join('')}</div>`;
    return `<div class="set-grp"><h4>${esc(t('set.control'))}</h4>${row('sens', t('set.sens'), .2, 3, .05)}${row('fov', t('set.fov'), 60, 100, 1)}</div>
      <div class="set-grp"><h4>${esc(t('set.audio'))}</h4>${row('vol', t('set.sfx'), 0, 1, .01)}${row('music', t('set.music'), 0, 1, .01)}</div>
      <div class="set-grp"><h4>${esc(t('set.gfx'))}</h4><div class="set-row"><span>${esc(t('set.quality'))}</span>${seg('quality', s.quality, [['low', t('set.low')], ['mid', t('set.mid')], ['high', t('set.high')]])}</div>
        <p class="pg-note">${esc(t('set.qualityHint'))}</p></div>
      <div class="set-grp"><h4>${esc(t('set.lang'))}</h4><div class="set-row"><span>${esc(t('set.langLabel'))}</span>${seg('lang', getLang(), [['de', 'Deutsch'], ['en', 'English']])}</div></div>`;
  }
  pageManual() {
    const t = this.app.t;
    const keys = [['W A S D', 'man.k.move'], ['Shift', 'man.k.run'], ['Space', 'man.k.jump'], ['LMB', 'man.k.lmb'], ['RMB', 'man.k.rmb'], ['E', 'man.k.e'], ['F', 'man.k.f'],
      ['G', 'man.k.g'], ['Q', 'man.k.q'], ['T', 'man.k.t'], ['Tab', 'man.k.tab'], ['Esc', 'man.k.esc']];
    const steps = ['man.s1', 'man.s2', 'man.s3', 'man.s4', 'man.s5', 'man.s6', 'man.s7'];
    const tips = ['man.t1', 'man.t2', 'man.t3', 'man.t4', 'man.t5', 'man.t6'];
    return `<div class="man">
      <section><h4>${esc(t('man.controls'))}</h4><table class="keys">${keys.map(([k, d]) => `<tr><td>${k.split(' ').map(cap).join('')}</td><td>${esc(t(d))}</td></tr>`).join('')}</table></section>
      <section><h4>${esc(t('man.flow'))}</h4><ol class="flow">${steps.map(s => `<li>${esc(t(s))}</li>`).join('')}</ol></section>
      <section><h4>${esc(t('man.tips'))}</h4><ul class="tips">${tips.map(s => `<li>${esc(t(s))}</li>`).join('')}</ul></section></div>`;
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
    // Fadenkreuz + Hinweis
    const P = I.prompt(), has = !!(P.title || P.keys.length > 0);
    const cr = this.$('.cross'); cr.classList.toggle('on', !!I.target && has); cr.classList.toggle('grab', P.keys.some(k => k[0] === 'LMB'));
    let html = '';
    if (P.title || P.keys.length) {
      html = `<div class="pr">${P.title ? `<div class="pr-t">${esc(P.title)}</div>` : ''}${P.sub ? `<div class="pr-s">${esc(P.sub)}</div>` : ''}`
        + (P.list?.length ? `<ul class="pr-l">${P.list.slice(0, 8).map(x => `<li class="${x.startsWith('✕') ? 'bad' : ''}">${esc(x.replace(/^✕ /, ''))}</li>`).join('')}${P.list.length > 8 ? `<li class="more">+${P.list.length - 8}</li>` : ''}</ul>` : '')
        + (P.keys.length ? `<div class="pr-k">${P.keys.map(([k, x]) => `<span>${cap(k)}<em>${esc(x)}</em></span>`).join('')}</div>` : '') + '</div>';
    }
    this.setHtml('.h-prompt', html);
    // Hand
    const hand = I.hand, cap0 = eco.handCap(), w = I.handWeight();
    let hh;
    if (I.carry) { const c = eco.contract(I.carry.cid); hh = `<div class="hd-n">${ic('crate')}<b>${esc(t('hud.case', { n: String(I.carry.cid).padStart(3, '0') }))}</b></div><div class="hd-s">${esc(c ? t('client.' + c.client) : '')}</div>`; }
    else if (hand.length) hh = `<div class="hd-n"><span class="hd-c">${hand.length}×</span><b>${esc(itemName(t, hand[0]))}</b></div>`;
    else hh = `<div class="hd-n dim"><b>${esc(t('hud.handEmpty'))}</b></div>`;
    hh += `<div class="hd-cap" title="${esc(t('hud.handCap'))}">${Array.from({ length: cap0 }, (_, i) => `<i class="${i < w ? 'f' : ''}"></i>`).join('')}<span>${w}/${cap0}</span></div>`;
    this.setHtml('.h-hand', hh);
    this.$('.h-hand').classList.toggle('idle', !hand.length && !I.carry);
    // Hinweis „klicken“ ohne Maussperre
    this.$('.h-lock').hidden = this.locked || this.hideLockHint || !this.lockedOnce;
    // Ziel des Tutorials
    this.renderObjective();
    // Seitenliste (seltener)
    this.hudT += dt; if (this.hudT > .3) { this.hudT = 0; this.renderSide(); }
  }
  setText(sel, s) { if (this.cache[sel] !== s) { this.cache[sel] = s; this.$(sel).textContent = s; } }
  setHtml(sel, s) { if (this.cache[sel] !== s) { this.cache[sel] = s; this.$(sel).innerHTML = s; } }
  renderObjective() {
    const v = this.tut.view(), box = this.$('.h-obj');
    if (!v) { box.hidden = true; this.cache['.h-obj'] = ''; return; }
    box.hidden = false;
    const html = `<div class="ob-h"><span>${esc(this.app.t('tut.head'))}</span><span>${v.i + 1} / ${v.n}</span></div><div class="ob-t">${esc(v.title)}</div>`
      + (v.hint ? `<div class="ob-s">${esc(v.hint)}</div>` : '') + (v.sub ? `<div class="ob-x">${esc(v.sub)}</div>` : '')
      + `<div class="ob-p">${Array.from({ length: v.n }, (_, i) => `<i class="${i < v.i ? 'd' : i === v.i ? 'c' : ''}"></i>`).join('')}</div>`;
    if (this.cache['.h-obj'] !== html) {
      const stepChanged = this.cache.objStep !== v.i; this.cache.objStep = v.i;
      this.cache['.h-obj'] = html; box.innerHTML = html;
      if (stepChanged) { box.classList.remove('new'); void box.offsetWidth; box.classList.add('new'); }
    }
  }
  // Rechte Spalte: laufende Aufträge, Lkw, Lieferungen
  renderSide() {
    const a = this.app, t = a.t, eco = a.eco, S = eco.S, rows = [];
    for (const c of eco.contracts()) {
      let st = t('status.' + c.status), cls = c.status;
      if (c.status === 'open') {
        const C = a.cases.ofContract(c.id);
        if (C) { const s = a.cases.status(C), n = s.rem.reduce((x, r) => x + r.qty, 0); st = s.done ? t('hud.sReady') : s.extra.length ? t('hud.sExtra') : t('hud.sMissing', { n }); cls = s.done ? 'ready' : 'open'; }
      }
      rows.push(`<div class="sc ${cls}"><b>${cid3(c.id)}</b><span>${esc(t('client.' + c.client))}</span><em>${esc(st)}</em></div>`);
    }
    const trucks = S.trucks.filter(x => x.status !== 'dock').map(x => {
      const ph = eco.truckPhase(x), back = x.status === 'back', rem = back ? x.t0 + 2 * x.dur - S.time : x.t0 + x.dur - S.time;
      return `<div class="sc truck"><b>${ic('truck')}${x.id + 1}</b><span>${esc(back ? t('hud.tBack') : t('region.' + x.dest))}</span><em>${clock(rem)}</em><i style="width:${(ph.phase === 'away' ? ph.p : back ? 1 : 0) * 100}%"></i></div>`;
    });
    const ords = S.orders.map(o => `<div class="sc order"><b>${ic('crate')}</b><span>${esc(t('hud.delivery'))}</span><em>${clock(o.at - S.time)}</em></div>`);
    const q = a.stations.chuteQueue.length;
    if (q) ords.push(`<div class="sc chute"><b>${ic('down')}</b><span>${esc(t('hud.inChute'))}</span><em>${q}</em></div>`);
    let html = '';
    if (rows.length) html += `<h5>${esc(t('hud.contracts'))}</h5>${rows.join('')}`;
    if (trucks.length) html += `<h5>${esc(t('hud.trucks'))}</h5>${trucks.join('')}`;
    if (ords.length) html += `<h5>${esc(t('hud.deliveries'))}</h5>${ords.join('')}`;
    if (!html) html = `<div class="sc idle"><span>${esc(t('hud.noContracts'))}</span><em>${cap('Tab')}</em></div>`;
    this.setHtml('.h-side', html);
  }

  // =====================================================================
  // Laptop
  // =====================================================================
  renderLaptop() {
    const t = this.app.t, tabs = [['contracts', 'doc'], ['shop', 'cart'], ['fleet', 'map'], ['upgrades', 'wrench'], ['books', 'book']];
    const tt = this.tut.tab();
    this.$('.lt-tabs').innerHTML = tabs.map(([id, icn]) => {
      let badge = '';
      if (id === 'contracts') { const n = this.app.eco.offers().length; badge = `<sup>${n}</sup>`; }
      if (id === 'shop' && Object.keys(this.cart).length) badge = `<sup>${Object.values(this.cart).reduce((a, b) => a + b, 0)}</sup>`;
      return `<button class="${this.tab === id ? 'on' : ''}${tt === id && this.tab !== id ? ' hint' : ''}" data-act="tab" data-tab="${id}">${ic(icn)}<span>${esc(t('lt.tab.' + id))}</span>${badge}</button>`;
    }).join('');
    this.renderLtStat();
    const body = this.$('.lt-body');
    body.className = 'lt-body tab-' + this.tab;
    if (this.tab === 'contracts') body.innerHTML = this.tabContracts();
    else if (this.tab === 'shop') { body.innerHTML = this.tabShop(); this.renderShopGrid(); this.renderInfo(); this.renderCart(); }
    else if (this.tab === 'fleet') body.innerHTML = this.tabFleet();
    else if (this.tab === 'upgrades') body.innerHTML = this.tabUpgrades();
    else body.innerHTML = this.tabBooks();
    this.ltSig = this.sig();
  }
  renderLtStat() {
    const e = this.app.eco, t = this.app.t;
    this.$('.lt-stat').innerHTML = `<span class="m">${money(e.S.money)}</span><span>${esc(t('hud.lvlShort', { n: e.level() }))}</span><span>${ic('clock')}${clock(e.S.time)}</span>`;
  }
  sig() { const e = this.app.eco, S = e.S; return [this.tab, S.money, e.level(), S.offers.map(o => o.id).join(), S.active.map(c => c.id + c.status).join(), S.orders.length, S.trucks.map(x => x.status).join(), this.tut.step()].join('|'); }
  tickLaptop(dt) {
    this.ltT += dt; if (this.ltT < .5) return; this.ltT = 0;
    const s = this.sig();
    if (this.tab === 'fleet' || (s !== this.ltSig && this.tab !== 'shop')) { this.renderLaptop(); return; }
    this.renderLtStat();
    const S = this.app.eco.S;
    for (const el of this.el.querySelectorAll('[data-exp]')) el.textContent = clock(+el.dataset.exp - S.time);
    if (this.tab === 'shop' && s !== this.ltSig) { this.ltSig = s; this.renderCart(); }
  }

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
      else if (onTruck) { what = `<div class="ac-ok">${ic('truck')}${esc(t('lt.onTruck', { n: onTruck.id + 1 }))} · <span data-exp="${onTruck.t0 + onTruck.dur}">${clock(onTruck.t0 + onTruck.dur - S.time)}</span></div>`; can = false; }
      return `<article class="act ${c.status}"><header><b>${cid3(c.id)}</b><span>${esc(t('client.' + c.client))} · ${esc(t('region.' + c.region))}</span><em class="st">${esc(t('status.' + c.status))}</em></header>
        <div class="ac-meta"><span>${esc(t('lt.station', { n: c.station + 1 }))}</span><span>${money(c.pay)}</span><span>+${c.xp} ${esc(t('lt.repShort'))}</span></div>${what}
        ${can ? `<button class="btn ghost sm" data-act="cancelC" data-id="${c.id}">${ic('x')}${esc(t('lt.cancel'))}</button>` : ''}</article>`;
    }).join('') || `<div class="empty">${esc(t('lt.noActive'))}</div>`;
    return `<div class="cols2"><section><h3>${esc(t('lt.offers'))}<small>${esc(t('lt.offersSub'))}</small></h3>${free ? '' : `<div class="warnbar">${ic('warn')}${esc(t('err.noStation'))}</div>`}<div class="tickets">${offers}</div></section>
      <section><h3>${esc(t('lt.active'))}<small>${esc(t('lt.activeSub', { n: eco.packCount() }))}</small></h3><div class="acts">${active}</div></section></div>`;
  }

  // ---------- b) Großhandel ----------
  tabShop() {
    const t = this.app.t, cats = [['w', 'lt.cat.w'], ['k', 'lt.cat.k'], ['m', 'lt.cat.m'], ['a', 'lt.cat.a']];
    return `<div class="shop"><div class="shop-l"><div class="shop-bar"><div class="seg">${cats.map(([c, k]) => `<button class="${this.shopCat === c ? 'on' : ''}" data-act="cat" data-c="${c}">${esc(t(k))}</button>`).join('')}</div>
      <input type="search" id="shopQ" placeholder="${esc(t('lt.search'))}" value="${esc(this.shopQ)}" autocomplete="off"></div>
      ${this.shopCat === 'k' ? `<div class="tipbar">${ic('star')}${esc(t('lt.kitTip'))}</div>` : ''}<div class="shop-grid"></div></div>
      <div class="shop-r"><div class="cart"></div><div class="info"></div></div></div>`;
  }
  itemTitle(key) { return itemName(this.app.t, { key, mods: [] }); }
  itemSub(key) {
    const t = this.app.t, k = kindOf(key);
    if (k.t === 'w' || k.t === 'k') return `${t('cls.' + k.cls)} · ${AMMO[WEAPONS[k.id].ammo].name}`;
    if (k.t === 'm') return `${t('mslot.' + MODS[k.id].slot)} · ${MODS[k.id].fits.map(c => t('cls.' + c)).join(', ')}`;
    return t('lt.ammoBox');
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
        <div class="it-r"><span class="price">${money(s.price)}</span>${s.locked ? `<span class="lk">${ic('lock')}${esc(t('hud.lvlShort', { n: s.lvl }))}</span>`
          : `<span class="qty">${n ? `<button class="q" data-act="sub" data-key="${s.key}">${ic('minus')}</button><i>${n}</i>` : ''}<button class="q add" data-act="add" data-key="${s.key}">${ic('plus')}</button></span>`}</div></div>`;
    }).join('') || `<div class="empty">${esc(t('lt.noHits'))}</div>`;
  }
  // Kleine Silhouette je Warenart
  glyph(key) {
    const k = kindOf(key);
    if (k.t === 'a') return `<svg viewBox="0 0 40 24"><rect x="6" y="6" width="28" height="14" rx="2" fill="#56603d"/><rect x="6" y="6" width="28" height="4" fill="#6b7750"/><rect x="16" y="3" width="8" height="4" rx="1" fill="#2b2e26"/><text x="20" y="17" font-size="5" text-anchor="middle" fill="#e7b21e" font-family="Barlow Condensed">${esc(AMMO[k.id].name)}</text></svg>`;
    if (k.t === 'k') return `<svg viewBox="0 0 40 24"><path d="M4 8l16-5 16 5v11l-16 4-16-4z" fill="#b89a68"/><path d="M4 8l16 4 16-4M20 12v11" stroke="#7d6845" stroke-width="1" fill="none"/><rect x="9" y="12" width="7" height="4" fill="#ece4cf"/></svg>`;
    if (k.t === 'm') { const s = MODS[k.id].slot; return `<svg viewBox="0 0 40 24">${s === 'optic' ? '<rect x="8" y="8" width="24" height="8" rx="4" fill="#2c3035"/><rect x="14" y="16" width="10" height="3" fill="#2c3035"/><circle cx="31" cy="12" r="3" fill="#7fb6d8"/>'
      : s === 'muzzle' ? '<rect x="6" y="9" width="28" height="6" rx="2" fill="#2c3035"/><path d="M10 9v6M14 9v6M18 9v6" stroke="#555" stroke-width="1"/>' : s === 'under' ? '<rect x="12" y="5" width="16" height="4" fill="#2c3035"/><rect x="17" y="9" width="6" height="12" rx="2" fill="#3a3f45"/>'
      : s === 'mag' ? '<path d="M15 4h10l-2 17h-6z" fill="#2c3035"/>' : '<rect x="9" y="8" width="20" height="8" rx="2" fill="#2c3035"/><circle cx="29" cy="12" r="2.5" fill="#e7b21e"/>'}</svg>`; }
    const cls = k.cls, L = { pistol: 14, smg: 22, rifle: 30, shotgun: 30, precision: 34, heavy: 32 }[cls] || 26, x0 = 20 - L / 2;
    return `<svg viewBox="0 0 40 24"><rect x="${x0}" y="8" width="${L}" height="4" rx="1" fill="#2c3035"/><path d="M${x0 + L * .35} 12h4l-1.5 8h-3z" fill="#2c3035"/>${cls !== 'pistol' ? `<path d="M${x0} 9h-3v6l3-1z" fill="#3a3f45"/>` : ''}${cls === 'smg' || cls === 'rifle' ? `<rect x="${x0 + L * .5}" y="12" width="3" height="6" fill="#3a3f45"/>` : ''}${cls === 'precision' ? `<rect x="${x0 + L * .3}" y="5" width="10" height="3" rx="1.5" fill="#3a3f45"/>` : ''}${cls === 'heavy' ? `<rect x="${x0 + L * .45}" y="12" width="6" height="6" fill="#56603d"/>` : ''}</svg>`;
  }
  renderInfo() {
    const box = this.$('.info'); if (!box) return;
    const t = this.app.t, key = this.shopSel;
    if (!key) { box.innerHTML = `<div class="info-empty">${ic('doc')}<span>${esc(t('lt.infoHint'))}</span></div>`; return; }
    const k = kindOf(key), rows = [];
    if (k.t === 'w' || k.t === 'k') {
      const W = WEAPONS[k.id];
      rows.push([t('lt.i.cls'), t('cls.' + W.cls)], [t('lt.i.cal'), AMMO[W.ammo].name], [t('lt.i.mounts'), W.mounts.length ? W.mounts.map(s => t('mslot.' + s)).join(', ') : '—']);
      rows.push([t('lt.i.full'), money(W.buy)], [t('lt.i.kit'), `${money(W.kit)} <em class="good">−${Math.round((1 - W.kit / W.buy) * 100)} %</em>`]);
      const mods = MOD_IDS.filter(m => fitsMod(k.id, m));
      rows.push([t('lt.i.mods'), mods.length ? mods.map(m => `<em class="chip">${esc(t('mod.' + m))}</em>`).join('') : '—']);
    } else if (k.t === 'm') {
      const M = MODS[k.id], ws = Object.keys(WEAPONS).filter(w => fitsMod(w, k.id));
      rows.push([t('lt.i.slot'), t('mslot.' + M.slot)], [t('lt.i.fits'), ws.map(w => `<em class="chip">${esc(WEAPONS[w].name)}</em>`).join('')], [t('lt.i.price'), money(M.buy)]);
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
    const total = keys.reduce((s, k) => s + kindOf(k).buy * this.cart[k], 0), after = S.money - total;
    const tutOrd = this.tut.id() === 'order';
    const lines = keys.map(k => `<li><span class="n">${esc(this.itemTitle(k))}</span><span class="qty"><button class="q" data-act="sub" data-key="${k}">${ic('minus')}</button><i>${this.cart[k]}</i><button class="q" data-act="add" data-key="${k}">${ic('plus')}</button></span><b>${money(kindOf(k).buy * this.cart[k])}</b></li>`).join('');
    const pend = S.orders.map(o => `<li>${ic('clock')}<span>${esc(t('lt.pending', { n: o.lines.reduce((x, l) => x + l.qty, 0) }))}</span><b data-exp="${o.at}">${clock(o.at - S.time)}</b></li>`).join('');
    box.innerHTML = `<h4>${ic('cart')}${esc(t('lt.cart'))}${keys.length ? `<button class="link" data-act="clearCart">${esc(t('lt.clear'))}</button>` : ''}</h4>
      <div class="need"><button class="btn ghost sm${tutOrd ? ' pulse' : ''}" data-act="need" data-kits="1" title="${esc(t('lt.needHint'))}">${ic('wrench')}${esc(t('lt.needKits'))}</button><button class="btn ghost sm" data-act="need" data-kits="0" title="${esc(t('lt.needHint'))}">${ic('crate')}${esc(t('lt.needFull'))}</button></div>
      ${keys.length ? `<ul class="cart-l">${lines}</ul>` : `<div class="empty sm">${esc(t('lt.cartEmpty'))}</div>`}
      <div class="cart-sum"><div><span>${esc(t('lt.total'))}</span><b>${money(total)}</b></div><div class="${after < 0 ? 'neg' : ''}"><span>${esc(t('lt.after'))}</span><b>${money(after)}</b></div>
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
        else add(l.key, l.qty);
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
    let trucks = '', routes = '';
    for (const x of S.trucks) {
      if (x.status === 'dock' || !x.dest) continue;
      const ph = eco.truckPhase(x), R = REGIONS[x.dest];
      let f = 0; if (ph.phase === 'away') f = ph.p < .5 ? ph.p * 2 : 2 - ph.p * 2; else if (x.status === 'back') f = 0;
      const p = x.dest === 'islands' ? [H[0] + (X(R.x) - H[0]) * f, H[1] + (R.y - H[1]) * f] : bez(R, f);
      routes += x.dest === 'islands' ? `<path class="route" d="M${H[0]} ${H[1]}L${X(R.x)} ${R.y}"/>` : `<path class="route" d="M${H[0]} ${H[1]}Q${(H[0] + X(R.x)) / 2 + (R.y - HOME.y) * .25} ${(H[1] + R.y) / 2 - (R.x - HOME.x) * .15} ${X(R.x)} ${R.y}"/>`;
      trucks += `<g class="trk" transform="translate(${p[0].toFixed(2)} ${p[1].toFixed(2)})"><circle r="3.2"/><text y="1.3">${x.id + 1}</text></g>`;
    }
    const home = `<g class="home" transform="translate(${H[0]} ${H[1]})"><rect x="-2.6" y="-2.6" width="5.2" height="5.2" transform="rotate(45)"/><text y="6.8">${esc(t('lt.home'))}</text></g>`;
    const svg = `<svg class="map" viewBox="0 0 160 100" preserveAspectRatio="xMidYMid meet">${this.mapBase()}<g class="routes">${routes}</g>${regions}${home}${trucks}</svg>`;
    // Liste der Lkw
    const cards = [];
    for (let i = 0; i < 3; i++) {
      const x = S.trucks[i], T = a.stations.trucks[i];
      if (!x) { cards.push(`<article class="trk-c locked"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${ic('lock')}${esc(t('lt.truckLocked'))}</em></header><p class="pg-note">${esc(t('lt.truckBuy', { name: t('up.' + ('truck' + (i + 1))) }))}</p></article>`); continue; }
      const ph = eco.truckPhase(x);
      if (x.status === 'dock') {
        const on = T ? a.stations.casesOnBed(T) : [], sealed = on.filter(C => C.sealed).slice(0, eco.truckCap());
        const ids = sealed.map(C => C.cid), fuel = ids.length ? eco.fuelCost(ids) : 0, trip = ids.length ? eco.tripTime(ids) : 0;
        const list = on.map(C => { const c = eco.contract(C.cid); return `<li class="${C.sealed ? '' : 'bad'}">${ic('crate')}<b>${cid3(C.cid)}</b><span>${esc(c ? t('client.' + c.client) + ' → ' + t('region.' + c.region) : '')}</span><em>${esc(C.sealed ? t('status.sealed') : t('lt.notSealed'))}</em></li>`; }).join('');
        cards.push(`<article class="trk-c dock"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${esc(t('phase.dock'))}</em></header>
          <div class="ac-meta"><span>${esc(t('hud.truckLoad', { n: sealed.length, cap: eco.truckCap() }))}</span>${ids.length ? `<span>${esc(t('lt.trip'))} ${clock(trip * 2)}</span><span>${esc(t('lt.fuel'))} ${money(fuel)}</span>` : ''}</div>
          ${list ? `<ul class="bed">${list}</ul>` : `<p class="pg-note">${esc(t('lt.bedEmpty'))}</p>`}
          <button class="btn hz${this.tut.id() === 'dispatch' && sealed.length ? ' pulse' : ''}" data-act="dispatch" data-i="${i}"${sealed.length ? '' : ' disabled'}>${ic('play')}${esc(t('lt.dispatch'))}</button></article>`);
      } else {
        const back = x.status === 'back', rem = back ? x.t0 + 2 * x.dur - S.time : x.t0 + x.dur - S.time, f = Math.min(1, (S.time - x.t0) / (2 * x.dur));
        const label = ph.phase === 'leaving' ? t('phase.leaving') : ph.phase === 'arriving' ? t('phase.arriving') : back ? t('phase.back') : t('phase.away');
        cards.push(`<article class="trk-c away"><header><b>${ic('truck')}${esc(t('hud.truck', { n: i + 1 }))}</b><em class="st">${esc(label)}</em></header>
          <div class="ac-meta"><span>${ic('pin')}${esc((x.stops || []).map(r => t('region.' + r)).join(' · '))}</span><span>${esc(back ? t('lt.etaHome') : t('lt.etaDest'))} ${clock(rem)}</span></div>
          <div class="prog"><i style="width:${(f * 100).toFixed(1)}%"></i><b style="left:50%"></b></div>
          <ul class="bed">${x.load.map(id => { const c = eco.contract(id); return `<li>${ic('crate')}<b>${cid3(id)}</b><span>${esc(c ? t('client.' + c.client) : t('status.shipped'))}</span><em>${c ? money(c.pay) : ''}</em></li>`; }).join('')}</ul></article>`);
      }
    }
    return `<div class="fleet"><div class="map-wrap">${svg}<div class="map-legend"><span><i class="lg-home"></i>${esc(t('lt.home'))}</span><span><i class="lg-reg"></i>${esc(t('lt.region'))}</span><span><i class="lg-trk"></i>${esc(t('lt.truckOnRoad'))}</span></div></div><div class="trk-list">${cards.join('')}</div></div>`;
  }

  // ---------- d) Ausbau ----------
  tabUpgrades() {
    const a = this.app, t = a.t, eco = a.eco, L = eco.level(), tutUp = this.tut.id() === 'upgrade';
    const cards = eco.upgradeList().map(u => {
      const U = UPGRADES[u.id], afford = eco.S.money >= u.cost;
      let state = '', btn = '';
      if (u.owned) state = `<div class="stamp">${esc(t('lt.owned'))}</div>`;
      else if (u.locked) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('lt.needLvl', { n: u.lvl }))}</button>`;
      else if (!u.needOk) btn = `<button class="btn ghost" disabled>${ic('lock')}${esc(t('lt.needUp', { name: t('up.' + U.need) }))}</button>`;
      else btn = `<button class="btn hz${tutUp && afford ? ' pulse' : ''}" data-act="upgrade" data-id="${u.id}"${afford ? '' : ' disabled'}>${ic('wrench')}${esc(afford ? t('lt.buy') : t('lt.noMoney'))}</button>`;
      return `<article class="up${u.owned ? ' owned' : ''}${u.locked || !u.needOk ? ' locked' : ''}"><header><b>${esc(t('up.' + u.id))}</b><span class="lv">${esc(t('hud.lvlShort', { n: u.lvl }))}</span></header>
        <p>${esc(t('upd.' + u.id))}</p>${U.need ? `<div class="req">${ic('lock')}${esc(t('lt.req', { name: t('up.' + U.need) }))}</div>` : ''}
        <footer><span class="cost${!u.owned && !u.locked && u.needOk && !afford ? ' neg' : ''}">${money(u.cost)}</span>${btn}</footer>${state}</article>`;
    });
    return `<h3>${esc(t('lt.tab.upgrades'))}<small>${esc(t('lt.upSub', { n: L }))}</small></h3><div class="ups">${cards.join('')}</div>`;
  }

  // ---------- e) Bücher ----------
  tabBooks() {
    const a = this.app, t = a.t, S = a.eco.S, st = a.eco.stats();
    const tiles = [['earned', money(st.earned), 'pos'], ['spent', money(st.spent), 'neg'], ['profit', signed(st.earned - st.spent), st.earned >= st.spent ? 'pos' : 'neg'],
      ['delivered', st.delivered], ['contracts', st.contracts], ['built', st.built], ['modded', st.modded], ['ordered', st.ordered], ['time', hours(S.time)]];
    // Kontostand rückwärts aus den Buchungen
    const log = S.log.slice(-40); let bal = S.money; const pts = [bal];
    for (let i = log.length - 1; i >= 0; i--) { bal -= log[i].n; pts.unshift(bal); }
    const mx = Math.max(...pts, 1), mn = Math.min(...pts, 0), W = 300, Hh = 70;
    const P = pts.map((v, i) => [(i / Math.max(1, pts.length - 1)) * W, Hh - ((v - mn) / (mx - mn || 1)) * (Hh - 8) - 4]);
    const chart = `<svg class="chart" viewBox="0 0 ${W} ${Hh}" preserveAspectRatio="none"><path class="area" d="M0 ${Hh}L${P.map(p => p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('L')}L${W} ${Hh}Z"/><polyline points="${P.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}"/></svg>`;
    const why = w => { const [k, id] = String(w || '').split(':'); const s = t('why.' + k); return (s === 'why.' + k ? (w || '—') : s) + (id ? ' · ' + t('up.' + id) : ''); };
    const rows = S.log.slice().reverse().map(e => `<tr><td>${clock(e.t)}</td><td>${esc(why(e.why))}</td><td class="${e.n >= 0 ? 'pos' : 'neg'}">${signed(e.n)}</td></tr>`).join('');
    return `<div class="books"><section><h3>${esc(t('lt.stats'))}</h3><div class="tiles">${tiles.map(([k, v, c]) => `<div class="tile ${c || ''}"><small>${esc(t('stat.' + k))}</small><b>${esc(v)}</b></div>`).join('')}</div>
      <h3>${esc(t('lt.balance'))}<small>${money(S.money)}</small></h3>${chart}</section>
      <section><h3>${esc(t('lt.log'))}<small>${esc(t('lt.logSub'))}</small></h3>${rows ? `<table class="ledger"><thead><tr><th>${esc(t('lt.time'))}</th><th>${esc(t('lt.what'))}</th><th>${esc(t('lt.amount'))}</th></tr></thead><tbody>${rows}</tbody></table>` : `<div class="empty">${esc(t('lt.noLog'))}</div>`}</section></div>`;
  }

  // =====================================================================
  // pro Bild
  // =====================================================================
  update(dt) {
    const a = this.app;
    if (this.mode === 'menu' && a.camera) {
      // langsam kreisende Kamera (nur im Titelmenü)
      this.orbitA += dt * .045;
      const c = a.camera, r = this.orbitA;
      c.position.set(Math.cos(r) * 10.5, 3.4 + Math.sin(r * .7) * .3, Math.sin(r) * 6.8);
      c.lookAt(Math.cos(r + 1.9) * 3, 1.1, Math.sin(r + 1.9) * 2);
    }
    if (a.started && a.eco) this.tut.update(dt);
    if (this.el.dataset.mode !== this.mode) this.el.dataset.mode = this.mode;
    if (this.mode === 'play' || this.mode === 'laptop') this.updateHud(dt);
    if (this.mode === 'laptop') this.tickLaptop(dt);
  }
}
void CLASSES;
