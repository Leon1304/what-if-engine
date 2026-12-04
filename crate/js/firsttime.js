// Erstmals-Hinweise (Leons Wunsch: „Wenn man das erste Mal eine Sache macht, wird sie erklärt.“) – Modul (app.use).
// API: app.firstTime(id, vars?) → beim ersten Auslösen eine kurze Erklärkarte (links Mitte): Titel 'ft.<id>', Text 'ftx.<id>' (i18n.js),
//   Tasten im Text als [E] / [LMB] / [RMB] / [Tab] … (wie im HUD gezeichnet). Nicht modal: das Spiel läuft weiter.
//   Eine Karte zur Zeit (Warteschlange), bleibt einige Sekunden bzw. bis zur passenden nächsten Aktion (HINTS[id].done), mindestens MIN s.
//   Nie im Menü/Pause, Laptop, Filmsequenz (Intro), Ansehen (V) – sie wartet dann. Gesehen = erst, wenn die Karte wirklich erschien.
//   Geführtes Tutorial (tutorial.js) aktiv und erklärt dasselbe (HINTS[id].tut = Schritt): Schritt erreicht → gilt als gesehen (keine Dopplung),
//   noch nicht erreicht → nichts (das Tutorial erklärt es später). PC-Führung (pctour.js) deckt 'laptop' ab.
// Auslöser: fast alles über vorhandene Ereignisse (app.on, siehe onEvent) und wenige Abfragen in update() (Schießstand, Tresor, Nacht, Regen).
//   Neue Funktionen: eine Zeile app.firstTime?.('<id>') an der Stelle, an der man es zum ersten Mal tut, + Eintrag in HINTS + Texte (crate/TUTORIAL.md).
// Gesehen-Liste: im Spielstand (mods.firsttime.seen = Namen; alte Stände ohne Liste: Grundlagen gelten als gesehen, sobald schon geliefert wurde).
// Koop: jeder Spieler eigene Hinweise. Host: Aktion eines Gasts (app.remoteActor) → Hinweis geht an diesen Gast ({t:'ft'}, coop.js), Ereignisse für
//   alle (global: Ruf-Stufe, Razzia …) zusätzlich an alle Gäste. Gast speichert nie → Liste in localStorage 'crate.hints.<Spielername>'.
// Einstellungen: settings.hints (an/aus, Standard an) · „Hinweise zurücksetzen“ (Optionsmenü, ui.js pageSettings → settingsHtml()).
// Schnittstelle (Tests): app.hints.state() · seen(id) · reset() · skip() (aktuelle Karte schließen) · HINTS
import { saveSettings } from './save.js';
import { TUT_STEPS } from './tutorial.js';
import { padCap, padDom } from './gamepad.js';

// ic = Symbol · tut = Tutorial-Schritt, der dasselbe erklärt · done = Ereignisse, die die Karte vorzeitig schließen · global = Ereignis für alle Spieler
// basic = gilt bei alten Ständen mit Lieferungen als gesehen · future = Auslöser bindet die zusammengeführte Funktion ein (Texte stehen schon)
export const HINTS = {
  // Grundlagen
  pick: { ic: 'hand', basic: true, done: ['put', 'throw'] },
  throw: { ic: 'hand', basic: true },
  rack: { ic: 'rack', done: ['label'] },
  pack: { ic: 'crate', tut: 'pack', basic: true, done: ['sealed'] },
  seal: { ic: 'crate', tut: 'seal', basic: true, done: ['carry'] },
  carryCase: { ic: 'crate', tut: 'carry', basic: true, done: ['placeCase'] },
  truckLoad: { ic: 'truck', tut: 'load', basic: true, done: ['dispatched'] },
  dispatch: { ic: 'truck', tut: 'dispatch', basic: true },
  // Werkbank
  kit: { ic: 'wrench', tut: 'kit', basic: true, done: ['built'] },
  parts: { ic: 'wrench', done: ['kit'] },
  built: { ic: 'wrench', tut: 'build', basic: true },
  modTray: { ic: 'wrench' },
  attach: { ic: 'wrench', tut: 'mod', basic: true },
  empties: { ic: 'cycle', done: ['returnEmpties'] },
  // Büro-PC
  laptop: { ic: 'laptop', tut: 'pc', basic: true },
  accept: { ic: 'doc', tut: 'accept', basic: true },
  order: { ic: 'cart', tut: 'order', basic: true, done: ['deliveryReady'] },
  chute: { ic: 'bell', tut: 'lever', basic: true, global: true, done: ['lever', 'delivered'] },
  upgrade: { ic: 'star', tut: 'upgrade', basic: true },
  hire: { ic: 'user' },
  strike: { ic: 'warn', global: true },
  software: { ic: 'chip' },
  // Lager & Transport
  padFull: { ic: 'warn', global: true },
  bigDelivery: { ic: 'truck', global: true },
  tote: { ic: 'crate', done: ['totePoured', 'toteDrop'] },
  woodcrate: { ic: 'crate', done: ['wcStored'] },
  wcStore: { ic: 'crate' },
  buyer: { ic: 'coin', done: ['wcSold', 'buyerPaid'] },   // erste Holzkiste für den Großabnehmer markiert (woodcrate.js 'wcMark')
  handTruck: { ic: 'dolly', done: ['cartLoad'] },
  palletJack: { ic: 'dolly', done: ['palletLift'] },
  forklift: { ic: 'dolly', done: ['palletLift', 'forkliftOut'] },
  // Logistik-Hilfen (logistics.js)
  logiLights: { ic: 'rack' },   // erstes Fach leuchtet grün/gelb für einen Auftrag
  logiGuide: { ic: 'rack', done: ['put'] },   // Wegweiser zum Etikett-Fach für die Ware in der Hand
  logiBoard: { ic: 'wrench' },   // Blick auf die Bau-Tafel über der Werkbank
  logiSheet: { ic: 'doc', done: ['sealed'] },   // Lieferschein im offenen Kistendeckel
  directpack: { ic: 'crate' },   // Ausbau „Direkt in die Kiste“ gekauft
  // Automaten
  belt: { ic: 'robot' },
  drone: { ic: 'robot' },
  assembler: { ic: 'robot', done: ['asmIn'] },
  robot: { ic: 'robot' },
  // Halle & Extras
  range: { ic: 'target' },
  safe: { ic: 'coin' },
  moneyButton: { ic: 'coin' },
  shop: { ic: 'store', global: true },
  lab: { ic: 'flask' },
  labSwitch: { ic: 'lock' },
  heat: { ic: 'flame', global: true },
  raid: { ic: 'siren', global: true },
  robbery: { ic: 'warn', global: true },
  incident: { ic: 'truck', global: true },
  levelUp: { ic: 'star', global: true },
  night: { ic: 'moon' },
  rain: { ic: 'drop' },
  // Funktionen aus anderen Zweigen (Texte fertig, Auslöser kommt beim Zusammenführen)
  recycle: { ic: 'cycle' },   // erstes Stück verschrottet (Ereignis 'recycle' aus recycle.js)
  carryStack: { ic: 'hand' },   // zweites Stück im Stapel bzw. erstes Einsammeln (LMB halten)
  vault: { ic: 'lock' },   // Waffenraum: erstes Einlagern (Waffe/Weste/Regal/Geld)
  vaultSwitch: { ic: 'lock' },   // Geheimtür zum ersten Mal geöffnet (vault.js)
  burglars: { ic: 'siren', global: true },
  reload: { ic: 'target' },
  magFill: { ic: 'target' },
  vest: { ic: 'shield' },
  mop: { ic: 'drop' },
  bodyDump: { ic: 'crate' },
  yardDoor: { ic: 'door' },
  // Hallen-Ereignisse (EVENTS-HALL.md; Auslöser in ev_*.js, radio.js, achievements.js; Texte ft./ftx. in i18n_hall.js)
  'ev.pigeons': { ic: 'warn', global: true }, 'ev.cat': { ic: 'star', global: true }, 'ev.power': { ic: 'flame', global: true }, 'ev.leak': { ic: 'drop', global: true },
  'ev.wrongDelivery': { ic: 'truck', global: true }, 'ev.inspector': { ic: 'doc', global: true }, 'ev.truckStuck': { ic: 'truck', global: true }, 'ev.storm': { ic: 'drop', global: true },
  radio: { ic: 'bell' }, achievements: { ic: 'star', global: true },
  // Konsumgüter & Pausenecke (consume.js; Texte in i18n_consume.js)
  consume: { ic: 'star' }, darts: { ic: 'target' }, cough: { ic: 'warn' },
};
export const HINT_IDS = Object.keys(HINTS);
const MIN = 3, GAP = .7, QMAX = 5;
// Ausbau → Hinweis (beim Kauf; erscheint nach dem Schließen des Laptops)
const UP_HINT = { assembler: 'assembler', sorter: 'drone', modbot: 'robot', packbot: 'robot', belt: 'belt', sw_dispatch: 'software', sw_reorder: 'software', sw_accept: 'software', directpack: 'directpack' };

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const IC = {
  hand: '<path d="M8 13V5.5a1.5 1.5 0 0 1 3 0V11M11 10V4a1.5 1.5 0 0 1 3 0v7M14 10.5V5.5a1.5 1.5 0 0 1 3 0V13M17 11a1.5 1.5 0 0 1 3 0v3a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L4 14.5a1.6 1.6 0 0 1 2.6-1.8L8 14"/>',
  crate: '<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
  rack: '<path d="M4 3v18M20 3v18M4 8h16M4 14h16M4 20h16"/><rect x="7" y="10" width="4" height="4"/><rect x="13" y="4" width="4" height="4"/>',
  truck: '<path d="M2 6h11v10H2zM13 9h4.5L21 12.5V16h-8z"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
  wrench: '<path d="M14.5 6.5a4 4 0 0 0 5 5L21 13l-8 8-4-4 8-8z" transform="translate(-3 -3)"/><path d="M4 20l6-6"/>',
  cycle: '<path d="M20 11a8 8 0 0 0-14.3-4.6L4 8.5M4 3.5v5h5M4 13a8 8 0 0 0 14.3 4.6l1.7-2.1M20 20.5v-5h-5"/>',
  laptop: '<rect x="4" y="4" width="16" height="11" rx="1"/><path d="M2 19h20l-2-4H4z"/>',
  doc: '<path d="M6 2h9l4 4v16H6z"/><path d="M14 2v5h5M9 12h7M9 16h7"/>',
  cart: '<path d="M2 3h3l2.5 11h11L21 6H6.2"/><circle cx="9" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/>',
  bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
  star: '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
  user: '<circle cx="12" cy="7.5" r="3.8"/><path d="M4.5 21c.6-4.4 3.6-7 7.5-7s6.9 2.6 7.5 7"/>',
  warn: '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 17.5v.5"/>',
  chip: '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 2.5v3.5M15 2.5v3.5M9 18v3.5M15 18v3.5M2.5 9h3.5M2.5 15h3.5M18 9h3.5M18 15h3.5"/>',
  dolly: '<path d="M6 3v15h13"/><path d="M3 3h3"/><rect x="9" y="7" width="8" height="8"/><circle cx="7.5" cy="20" r="1.8"/><circle cx="17.5" cy="20" r="1.8"/>',
  robot: '<path d="M3 21h9M7.5 21v-4l5-7 4.5 3"/><circle cx="7.5" cy="17" r="1.6"/><circle cx="12.5" cy="10" r="1.6"/><path d="M17 13l3-2.5M17 13l2.5 3"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
  coin: '<circle cx="12" cy="12" r="9"/><path d="M14.8 8.6c-.6-.9-1.6-1.4-2.8-1.4-1.7 0-2.9.9-2.9 2.2 0 3 6 1.6 6 4.6 0 1.3-1.3 2.3-3.1 2.3-1.3 0-2.4-.6-3-1.6M12 5.5v1.7M12 16.8v1.7"/>',
  store: '<path d="M3 9l1.5-5h15L21 9z"/><path d="M3 9v1.5a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0V9"/><path d="M5 13.5V21h14v-7.5M10 21v-5h4v5"/>',
  flask: '<path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
  lock: '<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
  flame: '<path d="M12 3c1 3.5 5 5.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 2.5-5 .3 1.8 1.2 2.8 2.5 3-.5-3 0-5.5 0-8z"/>',
  siren: '<path d="M6 18v-6a6 6 0 0 1 12 0v6"/><path d="M4 18h16v3H4zM12 2v2M4.2 5.2l1.4 1.4M19.8 5.2l-1.4 1.4"/>',
  moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
  drop: '<path d="M12 3c3 4 6 8 6 11a6 6 0 0 1-12 0c0-3 3-7 6-11z"/>',
  shield: '<path d="M12 3l8 3v6c0 4.6-3.4 8-8 9-4.6-1-8-4.4-8-9V6z"/>',
  door: '<path d="M5 21V3h11v18M3 21h18"/><circle cx="13" cy="12" r="1"/><path d="M16 5l4 1v15"/>',
};
const ic = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${IC[n] || IC.star}</svg>`;
// Tasten wie im HUD (ui.js cap): Maus mit hervorgehobener Taste, sonst Tastenkappe
const mouse = s => `<svg class="mouse" viewBox="0 0 16 22"><rect x="1.5" y="1.5" width="13" height="19" rx="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M8 1.5V9M1.5 9h13" stroke="currentColor" stroke-width="1.3"/><path d="${s === 'L' ? 'M7.3 2.3V8.3H2.3A5.6 5.6 0 0 1 7.3 2.3Z' : 'M8.7 2.3V8.3H13.7A5.6 5.6 0 0 0 8.7 2.3Z'}" fill="#e7b21e"/></svg>`;
const cap = k => padCap(k) || (k === 'LMB' ? mouse('L') : k === 'RMB' ? mouse('R') : `<kbd${k.length > 1 ? ' class="w"' : ''}>${esc(k)}</kbd>`);   // Controller: gamepad.js
export const richText = s => esc(s).replace(/\[([A-Za-z0-9]{1,6})\]/g, (_, k) => cap(k));

const CSS = `
#ft { position: fixed; left: 20px; top: 40%; z-index: 7; width: 372px; display: flex; gap: 12px; padding: 12px 16px 14px 12px; pointer-events: none;
  background: rgba(16,18,20,.92); border-left: 4px solid var(--hz, #e7b21e); box-shadow: 0 10px 28px rgba(0,0,0,.5); color: var(--text, #ebe7dc);
  opacity: 0; transform: translateX(-28px); transition: opacity .3s, transform .38s cubic-bezier(.2,.9,.3,1.25); }
#ft.on { opacity: 1; transform: none; }
#ft[hidden] { display: none; }
#ft .ft-ic { flex: none; width: 40px; height: 40px; display: grid; place-items: center; background: var(--hz, #e7b21e); color: #17181a;
  clip-path: polygon(50% 0, 100% 24%, 100% 76%, 50% 100%, 0 76%, 0 24%); }
#ft .ft-ic svg { width: 22px; height: 22px; }
#ft .ft-b { min-width: 0; flex: 1; }
#ft .ft-h { display: flex; justify-content: space-between; font: 700 11px var(--cond, sans-serif); letter-spacing: .24em; text-transform: uppercase; color: var(--hz, #e7b21e); }
#ft .ft-h em { font-style: normal; color: #8d949b; letter-spacing: .08em; }
#ft .ft-t { margin: 2px 0 5px; font: 700 21px/1.08 var(--cond, sans-serif); text-transform: uppercase; letter-spacing: .02em; color: #fff; }
#ft .ft-x { font-size: 14.5px; line-height: 1.55; color: #d8d4c8; }
#ft .ft-x kbd { min-width: 21px; height: 21px; padding: 0 5px; font-size: 13px; vertical-align: -3px; margin: 0 1px; border-bottom-width: 2px; }
#ft .ft-x .mouse { width: 17px; height: 23px; vertical-align: -6px; margin: 0 1px; }
#ft .ft-p { position: absolute; left: -4px; right: 0; bottom: 0; height: 3px; background: rgba(255,255,255,.08); }
#ft .ft-p i { display: block; height: 100%; width: 100%; background: var(--hz, #e7b21e); transform-origin: left; }
.set-row .btn.sm { padding: 6px 12px; font-size: 13px; justify-self: start; width: auto; }`;

export class FirstTime {
  constructor() { this.name = 'firsttime'; this.seenSave = new Set(); this.guestSet = null; this.queue = []; this.cur = null; this.gap = 0; this.pollT = 0; this.sentAll = new Set(); }
  init(app) {
    this.app = app; app.firstTime = (id, v, o) => this.fire(id, v, o); app.hints = this;
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    this.el = Object.assign(document.createElement('div'), { id: 'ft', hidden: true });
    this.el.innerHTML = '<div class="ft-ic"></div><div class="ft-b"><div class="ft-h"><span></span><em></em></div><div class="ft-t"></div><div class="ft-x"></div></div><div class="ft-p"><i></i></div>';
    (document.getElementById('ui') || document.body).appendChild(this.el);
    app.on((n, d) => { try { this.onEvent(n, d); } catch (e) { console.error('[firsttime]', e); } });
    // Optionsmenü: Schalter/Knopf (settingsHtml) – eigene data-ft, damit ui.js nur die Zeile einfügen muss
    document.addEventListener('click', e => {
      const b = e.target.closest?.('[data-ft]'); if (!b) return;
      const s = app.settings, a = b.dataset.ft;
      if (a === 'on' || a === 'off') { s.hints = a === 'on'; saveSettings(s); if (!s.hints) this.drop(); }
      else if (a === 'reset') { this.reset(); app.ui?.toast(app.t('set.hintsDone'), 'good'); }
      app.audio?.play('ui_click'); app.ui?.renderPage?.();
    });
  }
  get on() { return this.app.settings.hints !== false; }
  // ---------- Gesehen-Liste ----------
  _gKey() { return 'crate.hints.' + String(this.app.settings.coopName || 'player').trim().toLowerCase(); }
  _guest() {
    if (!this.guestSet) { let l = []; try { l = JSON.parse(localStorage.getItem(this._gKey()) || '[]'); } catch (e) { /* leer */ } this.guestSet = new Set(Array.isArray(l) ? l.filter(x => typeof x === 'string') : []); }
    return this.guestSet;
  }
  get set() { return this.app.coop?.guest ? this._guest() : this.seenSave; }
  seen(id) { return this.set.has(id); }
  mark(id) {
    const S = this.set; if (S.has(id)) return; S.add(id);
    if (S === this.guestSet) try { localStorage.setItem(this._gKey(), JSON.stringify([...S])); } catch (e) { /* voll */ }
  }
  reset() {
    this.set.clear(); this.drop(); this.sentAll.clear();
    if (this.app.coop?.guest) try { localStorage.setItem(this._gKey(), '[]'); } catch (e) { /* egal */ }
    for (const P of this.app.coop?.players?.values?.() || []) P.ftSent = null;
  }
  // Karte schließen, Warteschlange leeren
  drop() { this.queue = []; this.cur = null; this.gap = 0; this._hide(); }
  skip() { if (this.cur) { this.cur = null; this.gap = GAP; this._hide(); } }
  save() { return { seen: [...this.seenSave] }; }
  load(d) {
    if (this.app.coop?.guest) { this.drop(); return; }   // Gast: Welt vom Host – eigene Liste bleibt in localStorage
    this.seenSave = new Set(Array.isArray(d?.seen) ? d.seen.filter(x => typeof x === 'string') : []);
    // alter Stand ohne Liste: wer schon geliefert hat, kennt die Grundlagen
    const S = this.app.eco?.S;
    if (!d && S?.stats?.delivered > 0) for (const [id, H] of Object.entries(HINTS)) if (H.basic) this.seenSave.add(id);
    this.drop();
  }
  clear() { if (!this.app.coop?.guest) this.seenSave = new Set(); this.drop(); }

  // ---------- Auslösen ----------
  // true = in die Warteschlange gestellt
  fire(id, v, o = {}) {
    const a = this.app, H = HINTS[id]; if (!H || !a.eco) return false;
    const C = a.coop;
    if (C?.host) {
      // Aktion eines Gasts (läuft beim Host): Hinweis gehört ihm, einmal je Sitzung schicken
      if (a.remoteActor) { const P = a.remoteActor; P.ftSent ||= new Set(); if (!P.ftSent.has(id)) { P.ftSent.add(id); C._send?.(P.id, { t: 'ft', id, v: v || null }); } return false; }
      if (H.global && !this.sentAll.has(id) && C.players?.size) { this.sentAll.add(id); C._toAll?.({ t: 'ft', id, v: v || null }); }
    }
    if (!this.on || this.seen(id) || this.cur?.id === id || this.queue.some(q => q.id === id)) return false;
    const cov = this._covered(H, id); if (cov) { if (cov === 'seen') this.mark(id); return false; }
    if (this.queue.length >= QMAX) return false;   // kommt beim nächsten Mal wieder
    this.queue.push({ id, v: v || {}, src: o.src || '' }); return true;
  }
  // Erklärt das geführte Tutorial/die PC-Führung dasselbe? 'seen' = ja, schon erreicht · 'later' = kommt noch · '' = nein
  _covered(H, id) {
    const ui = this.app.ui, tut = ui?.tut;
    if (id === 'laptop') { const s = this.app.eco?.S?.pcTour; if (ui?.tour?.active?.() || s === 'done') return 'seen'; }
    if (!H.tut || !tut?.active?.()) return '';
    const at = TUT_STEPS.findIndex(s => s.id === H.tut);
    return at >= 0 && tut.step() >= at ? 'seen' : 'later';
  }
  // ---------- Ereignisse → Hinweise ----------
  onEvent(n, d) {
    if (n === 'newGame' || n === 'loaded' || n === 'imported') { this.drop(); return; }
    if (n === 'coop') { this.sentAll.clear(); if (d?.guest || d?.left) { this.guestSet = null; this.drop(); } return; }
    const F = (id, v) => this.fire(id, v), a = this.app, ia = a.interact;
    // laufende Karte: passende Aktion → bald schließen
    if (this.cur && HINTS[this.cur.id].done?.includes(n)) this.cur.doneHit = true;
    const mine = !d?.auto && !d?.staff;   // Automaten/Personal lösen nichts aus
    switch (n) {
      case 'recycle': F('recycle'); break;
      case 'gather': F('carryStack'); break;
      case 'vault': if (d?.open) F('vaultSwitch'); break;
      case 'vaultCash': case 'vaultHang': case 'vaultShelf': F('vault'); break;
      // Verteidigung (defense.js, burglars.js, blood.js)
      case 'burglaryStart': F('burglars'); break;
      case 'reloadStart': F('reload'); break;
      case 'fillStart': F('magFill'); break;
      case 'vestOn': F('vest'); break;
      case 'wipe': F('mop'); break;
      case 'bodyDumped': F('bodyDump'); break;
      case 'yardDoor': F('yardDoor'); break;
      case 'pick': {
        const k = d?.key || '';
        F('pick'); if ((ia?.hand?.length || 0) >= 2) F('carryStack');
        if (k.startsWith('k:')) F('kit'); else if (k.startsWith('e:')) F('empties'); else if (k.startsWith('p:')) F('parts');
        break;
      }
      case 'put': {
        const st = ia?.tStation?.(), tp = ia?.target?.point;
        if (ia?._caseMagnet?.()) F('pack');
        else if (st?.type === 'rack' || st?.type === 'hrack' || (tp && a.zones?.slotAt?.(tp))) F('rack');
        break;
      }
      case 'throw': F('throw'); break;
      case 'kit': if (mine) F('kit'); break;
      case 'part': F('parts'); break;
      case 'built': if (mine) F('built'); break;
      case 'modTray': F('modTray'); break;
      case 'attach': F('attach'); break;
      case 'modded': if (mine && d?.via !== 'jig') F('attach'); break;
      case 'returnEmpties': F('empties'); break;
      case 'sealed': if (mine) F('seal'); break;
      case 'carry': F('carryCase'); break;
      case 'placeCase': if (mine && d?.C && a.stations?.trucks?.some(T => T?.obj && a.stations.casesOnBed(T).includes(d.C))) F('truckLoad'); break;
      case 'dispatched': if (mine) F('dispatch'); break;
      case 'laptop': if (d?.open) F('laptop'); break;
      case 'accept': F('accept'); break;
      case 'order': F('order'); break;
      case 'deliveryReady': case 'lever': F('chute'); break;
      case 'upgrade': F('upgrade'); if (UP_HINT[d?.id]) F(UP_HINT[d.id]); break;
      case 'hire': F('hire'); break;
      case 'strike': if (d?.on) F('strike'); break;
      case 'padFull': F('padFull'); break;
      case 'bigDelivery': F('bigDelivery', { mode: d?.mode }); break;
      case 'toteCarry': F('tote'); break;
      case 'wcPut': F('woodcrate'); break;
      case 'wcStored': F('wcStore'); break;
      case 'wcMark': if (d?.on && !d?.quiet) F('buyer'); break;
      case 'vehicleGrab': if (d?.kind === 'cart') F('handTruck'); else if (d?.kind === 'jack') F('palletJack'); break;
      case 'cartLoad': F('handTruck'); break;
      case 'palletLift': if (d?.kind === 'jack') F('palletJack'); break;
      case 'forkliftIn': F('forklift'); break;
      case 'asmIn': F('assembler'); break;
      case 'secret': F('moneyButton'); break;
      case 'customer': F('shop'); break;
      case 'labSwitch': F('labSwitch'); break;
      case 'labInsert': case 'labStart': if (!d?.auto) F('lab'); break;
      case 'heatWarn': F('heat'); break;
      case 'raid': case 'raidStart': F('raid'); break;
      case 'tripEvent': F(d?.kind === 'robbery' ? 'robbery' : 'incident'); break;
      case 'levelUp': F('levelUp'); break;
    }
  }
  // Abfragen ohne eigenes Ereignis (nur, solange noch nicht gesehen)
  update(dt) {
    const a = this.app; this.pollT += dt; if (this.pollT < .3 || !a.started || !this.on) return; this.pollT = 0;
    const ia = a.interact, S = a.stations, h = ia?.handKind?.();
    if (!this.seen('range') && h?.key.startsWith('w:') && S?.canShoot?.(a.player.pos)) this.fire('range');
    if (!this.seen('safe') && ia?.tStation?.()?.type === 'safe') this.fire('safe');
    if (!this.seen('night') && (a.light?.night || 0) > .7) this.fire('night');
    if (!this.seen('rain') && (a.weather?.rain || 0) > .3) this.fire('rain');
  }
  // ---------- Anzeige ----------
  canShow() {
    const a = this.app, ui = a.ui;
    return !!(ui?.mode === 'play' && a.started && !a.paused && !a.cine?.run && !a.laptop3d?.active && !a.hands?.inspecting && !ui.modal
      && !document.getElementById('ui')?.classList.contains('cc-intro'));
  }
  frame(dt) {
    if (!this.el) return;
    const ok = this.canShow();
    if (!ok) { if (this.el.classList.contains('on')) this._hide(true); return; }
    if (this.cur) {
      const c = this.cur; c.t += dt;
      if (!this.el.classList.contains('on')) this._show(c);   // nach Pause/Laptop wieder einblenden
      const end = c.doneHit ? Math.max(MIN, Math.min(c.t, c.dur)) : c.dur;
      this.el.querySelector('.ft-p i').style.transform = `scaleX(${Math.max(0, 1 - c.t / c.dur).toFixed(3)})`;
      if (c.t >= end) { this.cur = null; this.gap = GAP; this._hide(); }
      else this._more();
      return;
    }
    if (this.gap > 0) { this.gap -= dt; return; }
    while (this.queue.length) {
      const q = this.queue.shift();
      if (!this.on || this.seen(q.id)) continue;
      const cov = this._covered(HINTS[q.id], q.id); if (cov) { if (cov === 'seen') this.mark(q.id); continue; }
      const t = this.app.t, text = t('ftx.' + q.id, q.v), words = text.split(/\s+/).length;
      this.cur = { id: q.id, v: q.v, t: 0, dur: Math.min(13, Math.max(6.5, 3.5 + words * .3)), doneHit: false };
      this.mark(q.id); this._show(this.cur); this.app.audio?.play('ui_ok', { vol: .5 });
      this.app.events?.('hint', { id: q.id });
      break;
    }
  }
  _more() { const n = this.queue.length, s = n ? '+' + n : ''; const em = this.el.querySelector('.ft-h em'); if (em.textContent !== s) em.textContent = s; }
  _show(c) {
    const t = this.app.t, el = this.el, H = HINTS[c.id];
    el.querySelector('.ft-ic').innerHTML = ic(H.ic);
    el.querySelector('.ft-h span').textContent = t('ft.head');
    el.querySelector('.ft-t').textContent = t('ft.' + c.id, c.v); padDom(el.querySelector('.ft-t'));   // Controller: Tastennamen → Symbole
    el.querySelector('.ft-x').innerHTML = richText(t('ftx.' + c.id, c.v));
    el.dataset.id = c.id; this._more();
    el.hidden = false; void el.offsetWidth; el.classList.add('on');
  }
  _hide(keep = false) {
    const el = this.el; if (!el) return; el.classList.remove('on');
    clearTimeout(this._hT); this._hT = setTimeout(() => { if (!el.classList.contains('on')) { el.hidden = true; if (!keep) delete el.dataset.id; } }, 380);
  }
  // Einstellungen (ui.js pageSettings)
  settingsHtml() {
    const t = this.app.t, on = this.on, n = this.set.size;
    return `<div class="set-grp"><h4>${esc(t('set.hints'))}</h4>
      <div class="set-row"><span>${esc(t('set.hintsLabel'))}</span><div class="seg"><button class="${on ? 'on' : ''}" data-ft="on">${esc(t('set.on'))}</button><button class="${on ? '' : 'on'}" data-ft="off">${esc(t('set.off'))}</button></div></div>
      <div class="set-row"><span>${esc(t('set.hintsSeen', { n }))}</span><button class="btn ghost sm" data-ft="reset"${n ? '' : ' disabled'}>${esc(t('set.hintsReset'))}</button></div>
      <p class="pg-note">${esc(t('set.hintsNote'))}</p></div>`;
  }
  state() { return { on: this.on, cur: this.cur?.id || null, queue: this.queue.map(q => q.id), seen: [...this.set], visible: !this.el.hidden && this.el.classList.contains('on'), shown: this.el.dataset.id || null }; }
}
