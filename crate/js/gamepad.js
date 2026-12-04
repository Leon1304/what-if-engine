// Controller-Steuerung (Gamepad-API, Leon 03.12.2026): Xbox-, PlayStation-, Switch-Pro- und andere Controller mit Standard-Belegung.
// Grundidee: der Controller „spielt Tastatur und Maus“ – Knöpfe lösen dieselben keydown/keyup- bzw. mousedown/mouseup-Ereignisse aus,
// auf die interact.js, lab.js, defense.js, vehicles.js, coop.js … schon hören. Neue Tasten in anderen Modulen brauchen nur einen Eintrag in BASE/ALT.
//   · Spielen: linker Stick = laufen (stufenlos, player.axis), rechter Stick = umschauen (player.yaw/pitch bzw. hands beim Ansehen)
//     RT = linke Maus, LT = rechte Maus, A = E, B = G, X = T, Y = Q, RB = Leertaste, L3 = rennen (bis zum Stehenbleiben), R3 = Knien an/aus (hält C)
//     Steuerkreuz ↑ R · ↓ F · ← B · → H, Ansicht = Tab (Laptop), Menü = Pause; LB halten = zweite Belegung (A = L, B = K, X = M, Y = V, ↑ = N)
//   · Menü, Pause, Laptop, Dialoge: Zeiger (linker Stick), A = klicken, B = zurück (Esc), rechter Stick = scrollen,
//     Steuerkreuz = zum nächsten Knopf in der Richtung (auf Schiebereglern/Auswahllisten: Wert ändern), LB/RB = Laptop-Reiter
//   · Textfelder: A öffnet eine Bildschirmtastatur (X löschen, Y Leerzeichen, RB/LB Großbuchstaben, Menü fertig, B schließen)
//   · Gabelstapler (player.ride): Stick setzt zusätzlich W/A/S/D (vehicles.js liest Tasten), ↑/↓ = Gabel (R/F halten)
// Ohne Maussperre: solange der Controller benutzt wird, gelten player.locked/ui.locked als gesetzt (forced); Maus/Tastatur übernehmen wieder,
// sobald sie benutzt werden. Tastenhinweise (ui.js cap, firsttime.js) zeigen dann Controller-Symbole (padCap), Stil nach Controller-Name.
// Einstellungen: settings.padSens (Umschauen), padInvert (Y-Achse), padRumble (Vibration). Tests: app.pad.fake = { id, buttons:[0..1], axes:[…] }.
// Test: node crate/tools/pad-test.mjs → PAD OK
import * as THREE from 'three';
import { t, getLang } from './i18n.js';

// Standard-Belegung (https://w3c.github.io/gamepad/#remapping): Knopf-Index → Kürzel
const BTN = ['fA', 'fB', 'fX', 'fY', 'LB', 'RB', 'LT', 'RT', 'VIEW', 'MENU', 'L3', 'R3', 'DU', 'DD', 'DL', 'DR', 'HOME'];
const IDX = Object.fromEntries(BTN.map((b, i) => [b, i]));
// Spielen: Knopf → Taste (KeyboardEvent.code) bzw. LMB/RMB; ALT = mit gehaltenem LB
export const BASE = { fA: 'KeyE', fB: 'KeyG', fX: 'KeyT', fY: 'KeyQ', RB: 'Space', LT: 'RMB', RT: 'LMB', R3: 'KeyC', DU: 'KeyR', DD: 'KeyF', DL: 'KeyB', DR: 'KeyH', VIEW: 'Tab' };
export const ALT = { fA: 'KeyL', fB: 'KeyK', fX: 'KeyM', fY: 'KeyV', DU: 'KeyN', DD: 'KeyX' };   // X = Stelle markieren (Koop, coopmark.js)
const KEYCHAR = c => c.startsWith('Key') ? c.slice(3).toLowerCase() : c === 'Space' ? ' ' : c;
// Hinweis-Kürzel (wie in P.keys / Handbuch) → Knopf(e)
const LABEL = c => c.startsWith('Key') ? c.slice(3) : c;
const BIND = { Esc: ['MENU'], Shift: ['L3'] };
for (const [b, c] of Object.entries(BASE)) BIND[LABEL(c)] = [b];
for (const [b, c] of Object.entries(ALT)) BIND[LABEL(c)] = ['LB', b];

const AIM = { cone: .13, snap: .2, slow: .5, pull: 1.1, range: 32 };   // Zielhilfe: Kegel (rad) für Bremse/Nachziehen · Einrasten beim Anvisieren · Bremsfaktor · Zug (rad/s) · Reichweite (m)
const DEAD = .17, LOOK = 1150, CUR = 1250, SCROLL = 1300;   // Totzone · Umschauen (Maus-Pixel/s bei Vollausschlag) · Zeiger (px/s) · Scrollen (px/s)
const CLICKABLE = 'button, a[href], input, select, textarea, label, [data-act], [data-sel], [data-tab]';
const NAV = '[data-act]:not([disabled]), button:not([disabled]), input:not([type=hidden]):not([disabled]), select, [data-sel]';
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const dz = (x, y) => { const m = Math.hypot(x, y); if (m < DEAD) return [0, 0, 0]; const k = Math.min(1, (m - DEAD) / (1 - DEAD)) / m; return [x * k, y * k, Math.min(1, m)]; };

// ---------- Symbole ----------
// Stil nach Controller-Name: Sony (054c) → PlayStation, Nintendo (057e) → Switch, sonst Xbox-Beschriftung
export const PAD = { on: false, style: 'xbox' };
const styleOf = id => /xbox|045e|xinput/i.test(id || '') ? 'xbox' : /054c|sony|playstation|dualsense|dualshock|wireless controller/i.test(id || '') ? 'ps' : /057e|nintendo|switch|joy-con/i.test(id || '') ? 'nin' : 'xbox';
const FACE = { xbox: { fA: 'A', fB: 'B', fX: 'X', fY: 'Y' }, ps: { fA: '✕', fB: '○', fX: '□', fY: '△' }, nin: { fA: 'B', fB: 'A', fX: 'Y', fY: 'X' } };
const SHOULDER = { xbox: { LB: 'LB', RB: 'RB', LT: 'LT', RT: 'RT', L3: 'LS', R3: 'RS', LS: 'LS', RS: 'RS' }, ps: { LB: 'L1', RB: 'R1', LT: 'L2', RT: 'R2', L3: 'L3', R3: 'R3', LS: 'L', RS: 'R' },
  nin: { LB: 'L', RB: 'R', LT: 'ZL', RT: 'ZR', L3: 'L3', R3: 'R3', LS: 'L', RS: 'R' } };
const dpad = d => `<svg class="pg-dp" viewBox="0 0 20 20"><path d="M7 1h6v6h6v6h-6v6H7v-6H1V7h6z" fill="none" stroke="currentColor" stroke-width="1.4"/>${d ? `<path d="${{ DU: 'M8 2h4v5H8z', DD: 'M8 13h4v5H8z', DL: 'M2 8h5v4H2z', DR: 'M13 8h5v4h-5z' }[d]}" fill="currentColor"/>` : ''}</svg>`;
// ein Knopf als Symbol (b: Kürzel aus BTN oder LS/RS/DPAD), style: 'xbox' | 'ps' | 'nin'
export function padGlyph(b, style = PAD.style) {
  if (b in FACE.xbox) return `<i class="pg pg-f pg-${style} pg-${b}">${FACE[style][b]}</i>`;
  if (b === 'DPAD' || b.startsWith('D') && b.length === 2) return `<i class="pg pg-d">${dpad(b === 'DPAD' ? '' : b)}</i>`;
  if (b === 'VIEW' || b === 'MENU') return `<i class="pg pg-s">${b === 'VIEW' ? '⧉' : '☰'}</i>`;
  if (b === 'LS' || b === 'RS' || b === 'L3' || b === 'R3') return `<i class="pg pg-st">${SHOULDER[style][b]}</i>`;
  return `<i class="pg pg-sh">${SHOULDER[style][b] || b}</i>`;
}
// Hinweis-Kürzel → Symbol(e), wenn gerade mit Controller gespielt wird; sonst null (ui.js/firsttime.js zeigen dann die Taste)
export function padCap(k, force = false) {
  if (!PAD.on && !force) return null;
  const b = BIND[k]; if (!b) return null;
  return `<span class="pgc">${b.map(x => padGlyph(x)).join('<b>+</b>')}</span>`;
}
// Handbuch: Controller-Belegung als Zeilen [Symbol-Html, Text-Schlüssel]
export function padManualRows(style = PAD.style) {
  const G = b => padGlyph(b, style), plus = (...a) => a.join('<b class="pg-plus">+</b>');
  const play = [[G('LS'), 'pad.k.move'], [G('RS'), 'pad.k.look'], [G('L3'), 'pad.k.run'], [G('RB'), 'man.k.jump'], [G('R3'), 'pad.k.crouch'],
    [G('RT'), 'man.k.lmb'], [G('LT'), 'man.k.rmb'], [G('fA'), 'man.k.e'], [G('fB'), 'man.k.g'], [G('fX'), 'man.k.t'], [G('fY'), 'man.k.q'],
    [G('DU'), 'man.k.r'], [G('DD'), 'man.k.f'], [G('DL'), 'man.k.b'], [G('DR'), 'man.k.h'],
    [plus(G('LB'), G('fA')), 'man.k.l'], [plus(G('LB'), G('fB')), 'man.k.k'], [plus(G('LB'), G('fX')), 'man.k.m'], [plus(G('LB'), G('fY')), 'man.k.v'], [plus(G('LB'), G('DU')), 'man.k.n'], [plus(G('LB'), G('DD')), 'man.k.x'],
    [G('VIEW'), 'man.k.tab'], [G('MENU'), 'man.k.esc']];
  const ui = [[G('LS'), 'pad.u.cursor'], [G('fA'), 'pad.u.click'], [G('fB'), 'pad.u.back'], [G('RS'), 'pad.u.scroll'], [G('DPAD'), 'pad.u.nav'], [plus(G('LB'), G('RB')), 'pad.u.tabs']];
  return { play, ui };
}

// ---------- Tastennamen in Fließtext (Tutorial, Meldungen, Laptop, Hinweise) ----------
// Nur im Controller-Modus: „[E]“, „(E)“, „Press E“, „mit E“, „E gedrückt halten“, „H = …“, „Tab“, „Esc“, Rechts-/Linksklick → Knopf-Symbole.
// Gilt nur für Text, nie für Tags/Attribute (padText teilt an Tags, padDom geht über Textknoten).
const KS = 'E|F|G|Q|T|R|H|B|K|L|M|N|V|C';
const RX = [
  [/\[W\]\[A\]\[S\]\[D\]|\bW A S D\b|\bWASD\b/g, () => `<span class="pgc">${padGlyph('LS')}</span>`],
  [/\[([A-Za-z0-9]{1,6})\]/g, (m, k) => padCap(k) || m],
  [/\b(LMB|RMB)\b/g, (m, k) => padCap(k)],
  [new RegExp(`(^|: |\\. |– )(${KS})(?=[ ,/])`, 'g'), (m, pre, k) => pre + (padCap(k) || k)],
  [/(\/ ?)(Leertaste|Space)\b/g, (m, pre) => pre + padCap('Space')],
  [new RegExp(`\\((${KS}|Tab|Esc)\\)`, 'g'), (m, k) => '(' + (padCap(k) || k) + ')'],
  [new RegExp(`\\b(Press|press|Drücke|drücke|Drück|drück|Hold|hold|Halte|halte|Taste|key|with|mit|per|or|oder|then|dann|und|and|reicht)( | / )(${KS})(?![\\wÄÖÜäöüß'’])`, 'g'), (m, w, sp, k) => w + sp + (padCap(k) || k)],
  [new RegExp(`(^|[\\s(·„“"])(${KS})(?= (?:gedrückt|drücken|halten|=|\\/))`, 'g'), (m, pre, k) => pre + (padCap(k) || k)],
  [/\bTab\b/g, () => padCap('Tab')], [/\b(Esc|ESC)\b/g, () => padCap('Esc')],
  [/\b(Rechtsklick|[Rr]ight-click)/g, () => padCap('RMB')], [/\b(Linksklick|[Ll]eft-click)/g, () => padCap('LMB')],
];
const padRep = txt => RX.reduce((s, [re, f]) => s.replace(re, f), txt);
// Html-Text (schon maskiert): Tastennamen ersetzen, Tags bleiben unberührt
export function padText(html) {
  if (!PAD.on || !html) return html;
  return String(html).split(/(<[^>]*>)/).map(p => p.startsWith('<') ? p : padRep(p)).join('');
}
// fertiges Element: Textknoten mit Tastennamen durch Symbole ersetzen (Laptop, Meldungen, Führung)
export function padDom(root) {
  if (!PAD.on || !root) return;
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), hits = [];
  for (let n = w.nextNode(); n; n = w.nextNode()) if (n.nodeValue.trim() && !n.parentElement?.closest('input,textarea,select,script,style,.pgc')) { const e = esc(n.nodeValue), r = padRep(e); if (r !== e) hits.push([n, r]); }
  for (const [n, r] of hits) { const sp = document.createElement('span'); sp.innerHTML = r; n.replaceWith(...sp.childNodes); }
}
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const CSS = `
.pgc { display: inline-flex; align-items: center; gap: 2px; vertical-align: middle; }
.pgc > b, .pg-plus { font-size: 10px; opacity: .7; margin: 0 1px; }
.pg { display: inline-grid; place-items: center; min-width: 22px; height: 22px; padding: 0 5px; box-sizing: border-box; font: 700 11px/1 system-ui, sans-serif; font-style: normal;
  color: #f2efe6; background: #26292c; border: 1.5px solid rgba(255,255,255,.55); border-radius: 6px; vertical-align: middle; }
.pg-f { border-radius: 50%; width: 22px; padding: 0; font-size: 12px; border-width: 2px; }
.pg-xbox.pg-fA { border-color: #6ac04a; color: #8de06a; } .pg-xbox.pg-fB { border-color: #e2493d; color: #ff6f63; }
.pg-xbox.pg-fX { border-color: #3d82e6; color: #6aa6ff; } .pg-xbox.pg-fY { border-color: #e9bd1d; color: #ffd84a; }
.pg-ps.pg-fA { border-color: #7aa3e6; color: #9cc0ff; } .pg-ps.pg-fB { border-color: #e1645a; color: #ff8a80; }
.pg-ps.pg-fX { border-color: #d07fc0; color: #f0a2df; } .pg-ps.pg-fY { border-color: #3fbf9c; color: #63e3bf; }
.pg-nin { border-color: #b9b9b9; color: #eee; }
.pg-sh { border-radius: 7px 7px 4px 4px; font-size: 10px; min-width: 26px; } .pg-st { border-radius: 50%; min-width: 22px; font-size: 9px; border-style: dashed; }
.pg-s { font-size: 12px; border-radius: 50%; width: 22px; padding: 0; } .pg-d { padding: 1px; border: 0; background: none; } .pg-dp { width: 20px; height: 20px; }
#padcur { position: fixed; left: 0; top: 0; z-index: 100000; width: 26px; height: 26px; margin: -13px 0 0 -13px; pointer-events: none; display: none;
  border: 2.5px solid #e7b21e; border-radius: 50%; box-shadow: 0 0 0 2px rgba(0,0,0,.55), 0 0 12px rgba(231,178,30,.5); }
#padcur::after { content: ''; position: absolute; left: 50%; top: 50%; width: 6px; height: 6px; margin: -3px 0 0 -3px; border-radius: 50%; background: #e7b21e; }
#padcur.on { display: block; } #padcur.down { transform: scale(.8); }
body.pad-ui .pad-hov { outline: 2px solid #e7b21e !important; outline-offset: 2px; }
body.pad-play #ui .h-lock { display: none !important; }
#padalt { position: fixed; left: 50%; bottom: 128px; transform: translateX(-50%); z-index: 8; display: none; gap: 4px 16px; grid-template-columns: auto auto; padding: 10px 14px;
  background: rgba(16,18,20,.88); border-top: 3px solid #e7b21e; font: 600 14px/1.2 var(--cond, system-ui), sans-serif; color: #ebe7dc; pointer-events: none; }
#padalt.on { display: grid; } #padalt h5 { grid-column: 1 / -1; margin: 0 0 2px; font: 700 11px var(--cond, sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #e7b21e; }
#padalt div { display: flex; align-items: center; gap: 8px; white-space: nowrap; }
#padosk { position: fixed; left: 50%; bottom: 24px; transform: translateX(-50%); z-index: 99999; display: none; padding: 12px; gap: 6px; flex-direction: column;
  background: rgba(16,18,20,.96); border: 1px solid #3a4046; border-top: 3px solid #e7b21e; box-shadow: 0 14px 40px rgba(0,0,0,.6); font: 600 15px/1 system-ui, sans-serif; color: #ebe7dc; }
#padosk.on { display: flex; } #padosk .ok-r { display: flex; gap: 6px; justify-content: center; }
#padosk .ok-v { min-height: 22px; padding: 6px 10px; margin-bottom: 4px; background: #0b0c0d; border: 1px solid #333a40; font-family: ui-monospace, monospace; white-space: pre; overflow: hidden; }
#padosk button { min-width: 40px; height: 40px; padding: 0 10px; background: #24282c; color: inherit; border: 1px solid #3a4046; font: inherit; cursor: pointer; }
#padosk button.w { min-width: 110px; } #padosk button.hz { background: #e7b21e; color: #17181a; border-color: #e7b21e; } #padosk button.on { background: #4a5058; }
#padosk .ok-h { display: flex; gap: 14px; justify-content: center; margin-top: 4px; font-size: 12px; color: #9aa1a8; align-items: center; }
`;

export class Pad {
  constructor() {
    this.name = 'pad'; this.prev = []; this.sent = {}; this.cur = { x: innerWidth / 2, y: innerHeight / 2 }; this.hov = null; this.down = null;
    this.run = false; this.forced = false; this.mouseAcc = 0; this.drive = {}; this.fake = null; this.gp = null; this.kickLast = 0; this.connected = new Set(); this.hold = []; this.crouch = false; this.warned = new Set();
  }
  init(app) {
    this.app = app; app.pad = this;
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    this.el = document.createElement('div'); this.el.id = 'padcur'; document.body.appendChild(this.el);
    this.osk = document.createElement('div'); this.osk.id = 'padosk'; document.body.appendChild(this.osk);
    this.alt = document.createElement('div'); this.alt.id = 'padalt'; document.body.appendChild(this.alt); this.altT = 0;
    this.osk.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) this.oskKey(b.dataset.k); });
    // Maus/Tastatur benutzt → zurück auf Maus (nur echte Ereignisse, die eigenen sind isTrusted = false)
    addEventListener('mousemove', e => { if (e.isTrusted) this.mouseAcc += Math.abs(e.movementX || 0) + Math.abs(e.movementY || 0); }, true);
    addEventListener('mousedown', e => { if (e.isTrusted) this.setOn(false); }, true);
    addEventListener('keydown', e => { if (e.isTrusted) this.setOn(false); }, true);
    addEventListener('wheel', e => { if (e.isTrusted) this.setOn(false); }, { capture: true, passive: true });
    addEventListener('gamepadconnected', e => { this.connected.add(e.gamepad.index); app.ui?.toast?.(t('pad.on', { name: shortName(e.gamepad.id) }), 'info'); });
    addEventListener('gamepaddisconnected', e => {
      this.connected.delete(e.gamepad.index); app.ui?.toast?.(t('pad.off'), 'bad');
      if (PAD.on && app.ui?.mode === 'play') app.ui.openPause();   // Controller weg mitten im Spiel → Pause
      this.releaseAll(); this.setOn(false);
    });
    app.on((name, d) => { const r = rumbleFor(app, name, d); if (r) this.rumble(...r); });
  }
  settings() { const s = this.app.settings; return { sens: s.padSens ?? 1, inv: !!s.padInvert, rumble: s.padRumble ?? true }; }
  // ---------- Controller lesen ----------
  read() {
    if (this.fake) return this.fake;
    const list = navigator.getGamepads ? [...navigator.getGamepads()].filter(Boolean) : [];
    if (!list.length) return null;
    // der zuletzt benutzte Controller (bei mehreren); sonst der erste
    const busy = list.find(g => g.buttons.some(b => b.pressed) || g.axes.some(a => Math.abs(a) > .5));
    if (busy) this.gpIndex = busy.index;
    return list.find(g => g.index === this.gpIndex) || list[0];
  }
  setOn(on) {
    if (PAD.on === on) return;
    PAD.on = on; this.mouseAcc = 0;
    if (!on) { this.releaseAll(); this.app.player && (this.app.player.axis = null); this.unforce(); this.hover(null); if (this.oskFor) this.oskClose(false); this.showAlt(false); }
    document.body.classList.toggle('pad', on);
  }
  frame(dt) {
    const a = this.app, U = a.ui; if (!U || !a.player) return;
    if (this.mouseAcc > 50) this.setOn(false); this.mouseAcc = Math.max(0, this.mouseAcc - dt * 200);
    const gp = this.read(); this.gp = gp;
    if (!gp) { this.prev = []; this.showCursor(false); return; }
    const val = i => { const b = gp.buttons[i]; return b == null ? 0 : typeof b === 'number' ? b : (b.value || (b.pressed ? 1 : 0)); };
    const btn = BTN.map((n, i) => val(i) > (n === 'LT' || n === 'RT' ? (this.prev[i] ? .3 : .45) : .5));   // Abzüge mit etwas Hysterese
    const ax = gp.axes || [];
    const [lx, ly, lm] = dz(ax[0] || 0, ax[1] || 0), [rx, ry, rm] = dz(ax[2] || 0, ax[3] || 0);
    if (btn.some((b, i) => b && !this.prev[i]) || lm > .35 || rm > .35) {
      this.setOn(true); PAD.style = styleOf(gp.id);
      // Browser kennt die Belegung nicht (mapping ''): Knöpfe können vertauscht sein → einmal je Controller sagen
      if (gp.mapping === '' && !this.warned.has(gp.id)) { this.warned.add(gp.id); U.toast?.(t('pad.nonstd'), 'bad'); }
    }
    const press = i => btn[i] && !this.prev[i], release = i => !btn[i] && this.prev[i];
    const uiMode = !!U.modal || U.mode === 'menu' || U.mode === 'pause' || U.mode === 'laptop';
    const play = U.mode === 'play' && !U.modal && !a.paused;
    document.body.classList.toggle('pad-ui', PAD.on && uiMode); document.body.classList.toggle('pad-play', PAD.on && play);
    if (PAD.on && play) this.force(); else this.unforce();
    if (!PAD.on) { this.prev = btn; this.showCursor(false); return; }
    if (play) this.playFrame(dt, btn, press, release, lx, ly, lm, rx, ry);
    else { this.releaseAll(); a.player.axis = null; this.setDrive({}); this.showAlt(false); }
    if (uiMode) this.uiFrame(dt, btn, press, release, lx, ly, rx, ry); else { this.showCursor(false); this.hover(null); if (this.oskFor) this.oskClose(false); }
    // Vibration bei Rückstoß/Stößen (player.kick steigt: Schuss, Treffer, Gabelstapler-Anstoß)
    const k = a.player.kick || 0; if (k > this.kickLast + .08) this.rumble(Math.min(1, (k - this.kickLast) * .9), Math.min(1, k - this.kickLast), 90); this.kickLast = k;
    this.prev = btn;
  }
  // ---------- Spielen ----------
  playFrame(dt, btn, press, release, lx, ly, lm, rx, ry) {
    const a = this.app, P = a.player, H = a.hands, s = this.settings();
    // Laufen: stufenlos; L3 = rennen, bis der Stick losgelassen wird
    if (press(IDX.L3)) { this.run = !this.run; if (this.run) this.setCrouch(false); }
    if (lm < .2) this.run = false;
    // R3 = Knien an/aus (Halten des Sticks beim Umschauen geht schlecht); aufstehen auch mit Rennen, Springen, Fahren
    if (press(IDX.R3)) this.setCrouch(!this.crouch);
    if (this.crouch && (press(IDX.RB) || P.ride)) this.setCrouch(false);
    P.axis = { f: -ly, r: lx, run: this.run };
    // Fahrzeug (Gabelstapler/Hubwagen): Tasten-Steuerung → W/A/S/D aus dem Stick
    this.setDrive(P.ride ? { KeyW: ly < -.35, KeyS: ly > .35, KeyA: lx < -.35, KeyD: lx > .35, ShiftLeft: this.run } : {});
    // Umschauen (Kurve: feiner in der Mitte), wie Mausbewegung in player.js / hands.js
    const cx = Math.sign(rx) * rx * rx, cy = Math.sign(ry) * ry * ry * (s.inv ? -1 : 1);
    const mx = cx * LOOK * s.sens * dt, my = cy * LOOK * s.sens * .8 * dt;
    if (mx || my) {
      if (H?.inspecting) { H.iy += mx * .007; H.ip = clamp(H.ip + my * .007, -1.45, 1.45); }
      else if (P.enabled) { const k = .0022 * P.sens * (this.aimState().ads ? .55 : 1) * (this.aimT ? AIM.slow : 1); P.yaw -= mx * k; P.pitch = clamp(P.pitch - my * k, -1.45, 1.45); }
    }
    this.aimAssist(dt, !!(mx || my));
    // Ansehen: Steuerkreuz ↑/↓ = näher/weiter (statt Mausrad)
    if (H?.inspecting && (press(IDX.DU) || press(IDX.DD))) { H.iz = clamp(H.iz + (press(IDX.DU) ? -.12 : .12), .7, 1.6); return; }
    if (H?.inspecting && press(IDX.fB)) { H.exit(); return; }   // B = zurück aus dem Ansehen
    // Menü-Knopf: Pause
    if (press(IDX.MENU)) { this.releaseAll(); if (H?.inspecting) H.exit(); a.ui.openPause(); a.player.unlock(); return; }
    // Knöpfe → Tasten/Maus (LB = zweite Belegung, solange gehalten); LB gehalten → Einblendung, was die Knöpfe jetzt tun
    const alt = btn[IDX.LB];
    this.altT = alt && !P.ride ? this.altT + dt : 0; this.showAlt(this.altT > .15);
    for (let i = 0; i < BTN.length; i++) {
      const n = BTN[i]; if (n === 'R3') continue;   // Knien: setCrouch
      if (press(i)) { const code = (alt && ALT[n]) || BASE[n]; if (code) { this.sent[i] = code; this.fire(code, true); } }
      else if (release(i) && this.sent[i]) { this.fire(this.sent[i], false); delete this.sent[i]; }
    }
  }
  // ---------- Zielhilfe (nur Controller, Einstellung padAim): Waffe gezogen, Einbrecher im Blick ----------
  // Bremse: im Kegel um das Fadenkreuz dreht der Stick langsamer · Nachziehen: solange man selbst zielt, folgt der Blick sanft
  // · Einrasten: beim Anvisieren (LT) springt der Blick ein Stück auf den nächsten Einbrecher. Durch Wände nichts.
  aimState() {
    const a = this.app, D = a.defense; if (!D) return { armed: false, ads: false };
    if (a.coop?.guest) { const pm = D.mir?.P?.[a.coop.myId]; return { armed: !!pm?.g, ads: !!pm?.ads }; }
    const s = D.st?.get(0); return { armed: !!s?.armed, ads: !!s?.ads };
  }
  aimTargets() {
    const B = this.app.burglars; if (!B) return [];
    if (this.app.coop?.guest) return [...(B.puppets?.values() || [])].filter(w => !w.lying).map(w => w.obj.position);
    return (B.R?.list || []).filter(b => !b.gone && !b.down).map(b => b.w.pos);
  }
  aimAssist(dt, looking) {
    const a = this.app, P = a.player, st = this.aimState(); this.aimT = null;
    const adsNow = st.armed && st.ads, adsOn = adsNow && !this.adsWas; this.adsWas = adsNow;
    if (!st.armed || a.settings.padAim === false || P.ride) return;
    const cam = a.camera, eye = cam.getWorldPosition(_e), best = { e: Infinity };
    for (const p of this.aimTargets()) {
      _t.set(p.x, p.y + 1.25, p.z); const d = _t.distanceTo(eye); if (d > AIM.range || d < .8) continue;
      const yaw = Math.atan2(-(_t.x - eye.x), -(_t.z - eye.z)), pitch = Math.atan2(_t.y - eye.y, Math.hypot(_t.x - eye.x, _t.z - eye.z));
      const dy = wrapA(yaw - P.yaw), dp = pitch - P.pitch, e = Math.hypot(dy, dp);
      if (e > (adsOn ? AIM.snap : AIM.cone) || e >= best.e) continue;
      const hit = a.phys?.ray?.(eye, _t.clone().sub(eye).normalize(), d - .4, ((0xffff) << 16) | 1);   // Wand dazwischen? (1 = G.STATIC in physics.js; nicht importiert, damit Node-Prüfskripte ohne Rapier laufen)
      if (hit) continue;
      Object.assign(best, { e, dy, dp });
    }
    if (best.e === Infinity) return;
    this.aimT = best;
    if (adsOn) { P.yaw += best.dy * .6; P.pitch = clamp(P.pitch + best.dp * .6, -1.45, 1.45); return; }
    if (looking) { const k = Math.min(1, AIM.pull * dt / Math.max(best.e, 1e-3)); P.yaw += best.dy * k * .5; P.pitch = clamp(P.pitch + best.dp * k * .5, -1.45, 1.45); }
  }
  fire(code, down) {
    const a = this.app;
    if (code === 'LMB' || code === 'RMB') {
      const b = code === 'LMB' ? 0 : 2, tgt = down ? a.renderer.domElement : window;
      tgt.dispatchEvent(new MouseEvent(down ? 'mousedown' : 'mouseup', { button: b, buttons: down ? (b ? 2 : 1) : 0, bubbles: true, cancelable: true, clientX: innerWidth / 2, clientY: innerHeight / 2 }));
      return;
    }
    document.body.dispatchEvent(new KeyboardEvent(down ? 'keydown' : 'keyup', { code, key: KEYCHAR(code), bubbles: true, cancelable: true }));
  }
  showAlt(on) {
    if (on) { const k = getLang() + PAD.style; if (this.altK !== k) { this.altK = k; this.alt.innerHTML = `<h5>${padGlyph('LB')} ${esc(t('pad.altH'))}</h5>` + Object.entries(ALT).map(([b, c]) => `<div>${padGlyph(b)}<span>${esc(t('pad.alt.' + LABEL(c).toLowerCase()))}</span></div>`).join(''); } }
    this.alt.classList.toggle('on', !!on);
  }
  releaseAll() { for (const [i, code] of Object.entries(this.sent)) { this.fire(code, false); delete this.sent[i]; } this.run = false; this.setDrive({}); this.setCrouch(false); }
  setCrouch(on) { if (this.crouch === on) return; this.crouch = on; this.fire('KeyC', on); }
  // Stick → Fahrtasten in player.keys (nur die selbst gesetzten wieder löschen)
  setDrive(want) {
    const K = this.app.player?.keys; if (!K) return;
    for (const k of Object.keys(this.drive)) if (!want[k]) { K[k] = false; delete this.drive[k]; }
    for (const [k, v] of Object.entries(want)) if (v) { K[k] = true; this.drive[k] = true; }
  }
  // Maussperre vortäuschen, solange mit Controller gespielt wird
  force() { const a = this.app; if (!a.player.locked || !a.ui.locked) { a.player.locked = true; a.ui.locked = true; a.ui.lockedOnce = true; this.forced = true; } }
  unforce() { if (!this.forced) return; this.forced = false; if (!document.pointerLockElement) { this.app.player.locked = false; this.app.ui.locked = false; } }
  // ---------- Menüs, Laptop, Dialoge: Zeiger ----------
  uiFrame(dt, btn, press, release, lx, ly, rx, ry) {
    // Steuerkreuz gehalten: nach 0,42 s alle 0,11 s weiter (lange Listen, Regler)
    const rp = i => { if (!btn[i]) { this.hold[i] = 0; return false; } if (press(i)) { this.hold[i] = 0; return true; } this.hold[i] = (this.hold[i] || 0) + dt; if (this.hold[i] > .42) { this.hold[i] -= .11; return true; } return false; };
    const c = this.cur, sp = CUR * (.25 + .75 * Math.hypot(lx, ly)) * dt * (this.hov ? .6 : 1);   // über Knöpfen langsamer (leichter zu treffen)
    if (lx || ly) { c.x = clamp(c.x + lx * sp, 2, innerWidth - 2); c.y = clamp(c.y + ly * sp, 2, innerHeight - 2); this.snapTo = null; }
    else if (this.moved && !this.down && !document.elementFromPoint(c.x, c.y)?.closest?.(CLICKABLE)) this.snapTo = this.snapNear(42);   // Stick los neben einem Knopf → hinziehen
    this.moved = !!(lx || ly);
    if (this.snapTo) { const k = 1 - Math.exp(-dt * 22); c.x += (this.snapTo.x - c.x) * k; c.y += (this.snapTo.y - c.y) * k; if (Math.hypot(this.snapTo.x - c.x, this.snapTo.y - c.y) < .8) this.snapTo = null; }
    this.showCursor(true);
    const el = document.elementFromPoint(c.x, c.y);
    if (el !== this.under) { if (this.under) this.mouse(this.under, 'mouseout'); if (el) { this.mouse(el, 'mouseover'); } this.under = el; }
    if (lx || ly) { if (el) this.mouse(el, 'mousemove'); if (this.down?.range) this.rangeAt(this.down.range); }
    this.hover(el?.closest?.(CLICKABLE) || null);
    // Scrollen: rechter Stick
    if (ry || rx) { const sc = scrollable(el); if (sc) { sc.scrollTop += Math.sign(ry) * ry * ry * SCROLL * dt; sc.scrollLeft += Math.sign(rx) * rx * rx * SCROLL * dt; } }
    // A = klicken (drücken → mousedown, loslassen → mouseup + click)
    if (press(IDX.fA)) this.pressAt(el);
    if (release(IDX.fA)) this.releaseAt();
    this.el.classList.toggle('down', !!btn[IDX.fA]);
    // Bildschirmtastatur: X = löschen, Y = Leerzeichen, Menü = fertig, B = schließen
    if (this.oskFor) {
      if (!this.oskFor.isConnected) this.oskClose(false);
      else {
        if (press(IDX.fX)) this.oskKey('⌫'); if (press(IDX.fY)) this.oskKey(' '); if (press(IDX.LB) || press(IDX.RB)) this.oskKey('⇧');
        if (press(IDX.MENU)) this.oskKey('OK'); if (press(IDX.fB)) this.oskClose(false);
        for (const [d, dx, dy] of [['DU', 0, -1], ['DD', 0, 1], ['DL', -1, 0], ['DR', 1, 0]]) if (rp(IDX[d])) this.dpad(dx, dy);
        return;
      }
    }
    // B = zurück; Menü-Knopf = Esc (Pause → weiter); Ansicht = Tab (Laptop zu)
    if (press(IDX.fB) || press(IDX.MENU)) {
      const f = document.activeElement;
      if (f && /INPUT|SELECT|TEXTAREA/.test(f.tagName) && press(IDX.fB)) f.blur();
      else this.key('Escape');
    }
    if (press(IDX.VIEW)) this.key('Tab');
    // LB/RB = Laptop-Reiter wechseln
    if (press(IDX.LB) || press(IDX.RB)) this.tabStep(press(IDX.RB) ? 1 : -1);
    // Steuerkreuz: Werte auf Reglern/Listen, sonst nächster Knopf
    for (const [d, dx, dy] of [['DU', 0, -1], ['DD', 0, 1], ['DL', -1, 0], ['DR', 1, 0]]) if (rp(IDX[d])) this.dpad(dx, dy);
  }
  key(code) { (document.activeElement && document.activeElement !== document.body ? document.activeElement : document.body).dispatchEvent(new KeyboardEvent('keydown', { code, key: code, bubbles: true, cancelable: true })); }
  mouse(el, type, extra = {}) { el.dispatchEvent(new MouseEvent(type, { bubbles: true, cancelable: true, clientX: this.cur.x, clientY: this.cur.y, view: window, ...extra })); }
  pressAt(el) {
    if (!el) return;
    const f = el.closest('input, select, textarea');
    if (f && (f.tagName !== 'INPUT' || !/^(checkbox|radio|button|submit|file)$/.test(f.type))) {
      f.focus();
      if (f.type === 'range') { this.down = { range: f }; this.rangeAt(f); }
      else if (f.tagName === 'TEXTAREA' || /^(text|search|number|email|url|tel|password|)$/.test(f.type)) this.oskOpen(f);   // Textfeld: Bildschirmtastatur
      return;
    }
    this.mouse(el, 'mousedown', { button: 0, buttons: 1 }); this.down = { el };
  }
  releaseAt() {
    const d = this.down; this.down = null; if (!d) return;
    if (d.range) { d.range.dispatchEvent(new Event('change', { bubbles: true })); return; }
    const el = document.elementFromPoint(this.cur.x, this.cur.y) || d.el;
    this.mouse(el, 'mouseup', { button: 0 });
    if (d.el.isConnected && (d.el === el || d.el.contains(el) || el.contains(d.el))) this.mouse(el, 'click', { button: 0, detail: 1 });
  }
  // Schieberegler: Wert aus der Zeigerposition
  rangeAt(r) {
    const b = r.getBoundingClientRect(); if (!b.width) return;
    const k = clamp((this.cur.x - b.left) / b.width, 0, 1), min = +r.min || 0, max = +(r.max || 100), step = +r.step || 1;
    const v = clamp(Math.round((min + k * (max - min)) / step) * step, min, max);
    if (+r.value !== v) { r.value = v; r.dispatchEvent(new Event('input', { bubbles: true })); }
  }
  dpad(dx, dy) {
    const f = document.activeElement;
    if (f?.tagName === 'INPUT' && f.type === 'range' && dx) { dx > 0 ? f.stepUp() : f.stepDown(); f.dispatchEvent(new Event('input', { bubbles: true })); f.dispatchEvent(new Event('change', { bubbles: true })); return; }
    if (f?.tagName === 'SELECT' && dy) { const n = clamp(f.selectedIndex + dy, 0, f.options.length - 1); if (n !== f.selectedIndex) { f.selectedIndex = n; f.dispatchEvent(new Event('change', { bubbles: true })); } return; }
    if (f && f !== document.body && /INPUT|SELECT/.test(f.tagName) && f !== this.oskFor) f.blur();
    const to = this.nearest(dx, dy);
    if (to) {
      const b = to.getBoundingClientRect(); this.cur.x = clamp(b.left + b.width / 2, 2, innerWidth - 2); this.cur.y = clamp(b.top + b.height / 2, 2, innerHeight - 2);
      to.scrollIntoView?.({ block: 'nearest', inline: 'nearest' });
      const nb = to.getBoundingClientRect(); this.cur.x = clamp(nb.left + nb.width / 2, 2, innerWidth - 2); this.cur.y = clamp(nb.top + nb.height / 2, 2, innerHeight - 2);
    }
  }
  // nächstes sichtbares, anklickbares Element in Richtung (dx, dy)
  nearest(dx, dy) {
    const c = this.cur, hit = document.elementFromPoint(c.x, c.y)?.closest?.(NAV);
    let best = null, bs = Infinity;
    for (const el of document.querySelectorAll(NAV)) {
      if (el === hit || el.closest('[hidden]')) continue;
      const b = el.getBoundingClientRect(); if (b.width < 4 || b.height < 4 || b.bottom < 0 || b.top > innerHeight || b.right < 0 || b.left > innerWidth) continue;
      const x = b.left + b.width / 2, y = b.top + b.height / 2, top = document.elementFromPoint(clamp(x, 1, innerWidth - 1), clamp(y, 1, innerHeight - 1));
      if (!top || !(el === top || el.contains(top) || top.contains(el))) continue;   // verdeckt (Menü hinter dem Laptop …)
      const ex = x - c.x, ey = y - c.y, along = ex * dx + ey * dy, side = Math.abs(ex * dy - ey * dx);
      if (along < 6) continue;
      const sc = along + side * 2.2; if (sc < bs) { bs = sc; best = el; }
    }
    return best;
  }
  // nächster sichtbarer Knopf innerhalb r Pixel um den Zeiger (Mitte, bzw. nächster Punkt bei großen Flächen)
  snapNear(r) {
    const c = this.cur; let best = null, bd = r;
    for (const el of document.querySelectorAll(NAV)) {
      if (el.closest('[hidden]')) continue; const b = el.getBoundingClientRect(); if (b.width < 4 || b.height < 4) continue;
      if (b.right < c.x - r || b.left > c.x + r || b.bottom < c.y - r || b.top > c.y + r) continue;
      const x = clamp(c.x, b.left + Math.min(10, b.width / 2), b.right - Math.min(10, b.width / 2)), y = clamp(c.y, b.top + Math.min(8, b.height / 2), b.bottom - Math.min(8, b.height / 2));
      const d = Math.hypot(x - c.x, y - c.y); if (d >= bd) continue;
      const top = document.elementFromPoint(x, y); if (!top || !(el === top || el.contains(top) || top.contains(el))) continue;
      bd = d; best = { x, y };
    }
    return best;
  }
  tabStep(d) {
    const tabs = [...document.querySelectorAll('#laptop .lt-tabs [data-tab]')].filter(b => b.offsetParent);
    if (!tabs.length) return;
    const i = tabs.findIndex(b => b.classList.contains('on') || b.classList.contains('act') || b.dataset.tab === this.app.ui.tab);
    tabs[(Math.max(0, i) + d + tabs.length) % tabs.length].click();
  }
  hover(el) { if (el === this.hov) return; this.hov?.classList.remove('pad-hov'); this.hov = el; el?.classList.add('pad-hov'); }
  showCursor(on) {
    this.el.classList.toggle('on', on);
    if (on) this.el.style.transform = `translate(${this.cur.x}px, ${this.cur.y}px)`;
  }
  // ---------- Bildschirmtastatur (Textfelder: Suche, Koop-Code, Name …) ----------
  // Tasten sind Knöpfe: Zeiger/Steuerkreuz wie überall, A tippt. Fertig: Menü-Knopf oder „OK“ (change + Enter ans Feld), B schließt.
  oskOpen(f) {
    this.oskFor = f; this.oskShift = /code/i.test(f.id + f.name + (f.placeholder || '')) || getComputedStyle(f).textTransform === 'uppercase';
    this.oskRender(); this.osk.classList.add('on');
    const b = this.osk.querySelector('[data-k]').getBoundingClientRect(); this.cur.x = b.left + b.width / 2; this.cur.y = b.top + b.height / 2;
  }
  oskRender() {
    const sh = this.oskShift, f = this.oskFor, num = f?.type === 'number';
    const rows = num ? ['789', '456', '123', '0.-'] : getLang() === 'de' ? ['1234567890', 'qwertzuiop', 'asdfghjkl-', 'yxcvbnm_.@'] : ['1234567890', 'qwertyuiop', 'asdfghjkl-', 'zxcvbnm_.@'];
    const k = c => { const v = sh && !num ? c.toUpperCase() : c; return `<button data-k="${esc(v)}">${esc(v)}</button>`; };
    this.osk.innerHTML = `<div class="ok-v"></div>${rows.map(r => `<div class="ok-r">${[...r].map(k).join('')}</div>`).join('')}
      <div class="ok-r">${num ? '' : `<button class="w${sh ? ' on' : ''}" data-k="⇧">⇧</button>`}<button class="w" data-k=" ">␣</button><button class="w" data-k="⌫">⌫</button><button class="w hz" data-k="OK">OK</button></div>
      <div class="ok-h">${padGlyph('fX')} ⌫ ${padGlyph('fY')} ␣ ${num ? '' : padGlyph('RB') + ' ⇧ '}${padGlyph('MENU')} OK ${padGlyph('fB')} ✕</div>`;
    this.oskShow();
  }
  oskShow() { const v = this.osk.querySelector('.ok-v'); if (v) v.textContent = (this.oskFor?.value || '') + '▏'; }
  oskKey(k) {
    const f = this.oskFor; if (!f) return;
    if (k === 'OK') return this.oskClose(true);
    if (k === '⇧') { this.oskShift = !this.oskShift; return this.oskRender(); }
    const max = f.maxLength > 0 ? f.maxLength : 1e9;
    if (k === '⌫') f.value = f.value.slice(0, -1);
    else if (f.value.length < max) f.value += k;
    f.dispatchEvent(new Event('input', { bubbles: true })); this.oskShow();
  }
  oskClose(done) {
    const f = this.oskFor; this.oskFor = null; this.osk.classList.remove('on'); if (!f) return;
    if (done && f.isConnected) { f.dispatchEvent(new Event('change', { bubbles: true })); f.dispatchEvent(new KeyboardEvent('keydown', { code: 'Enter', key: 'Enter', bubbles: true, cancelable: true })); }
    if (f.isConnected) { const b = f.getBoundingClientRect(); this.cur.x = b.left + b.width / 2; this.cur.y = b.top + b.height / 2; }
    f.blur?.();
  }
  // ---------- Vibration ----------
  rumble(strong, weak, ms) {
    if (!PAD.on || !this.settings().rumble) return;
    const v = this.gp?.vibrationActuator; this.lastRumble = { strong, weak, ms };
    try { v?.playEffect?.('dual-rumble', { duration: ms, strongMagnitude: clamp(strong, 0, 1), weakMagnitude: clamp(weak, 0, 1) })?.catch?.(() => {}); } catch (e) { /* nicht unterstützt */ }
  }
}
const RUMBLE = { pick: [0, .18, 40], put: [0, .15, 40], throw: [.2, .35, 80], carry: [.35, .3, 120], placeCase: [.4, .3, 110], lid: [.2, .3, 90], asmStep: [.1, .3, 60],
  attach: [.15, .3, 70], lever: [.3, .2, 120], levelUp: [.3, .5, 260], sealed: [.25, .35, 110], built: [.2, .4, 140], paid: [.1, .35, 160],
  deliveryReady: [.12, .3, 130], delivered: [.3, .15, 140], truckBack: [.25, .1, 180], burglaryStart: [.55, .35, 450], forkliftIn: [.35, .2, 160], palletLift: [.2, .15, 90] };
// eigene Aktion? (Host = 0, Koop-Gast = seine Id; Ereignisse ohne aid gelten für alle)
const mine = (app, d) => d?.aid == null || d.aid === (app.coop?.guest ? app.coop.myId : 0);
function rumbleFor(app, name, d) {
  if (name === 'shot') return mine(app, d) && d.hits > 0 ? [.3, .5, 70] : null;   // Treffer: kurzer harter Ruck (Rückstoß kommt über player.kick)
  if (name === 'hurt') return mine(app, d) ? [.8, .6, 240] : null;
  if (name === 'knockout') return mine(app, d) ? [1, 1, 600] : null;
  return RUMBLE[name] || null;
}
const _e = new THREE.Vector3(), _t = new THREE.Vector3();
const wrapA = x => { while (x > Math.PI) x -= 2 * Math.PI; while (x < -Math.PI) x += 2 * Math.PI; return x; };
const shortName = id => String(id || 'Gamepad').replace(/\s*\(.*?\)\s*/g, ' ').replace(/Vendor:.*$/i, '').trim().slice(0, 40) || 'Gamepad';
function scrollable(el) {
  for (let e = el; e && e !== document.body; e = e.parentElement) {
    const s = getComputedStyle(e);
    if ((/(auto|scroll)/.test(s.overflowY) && e.scrollHeight > e.clientHeight + 2) || (/(auto|scroll)/.test(s.overflowX) && e.scrollWidth > e.clientWidth + 2)) return e;
  }
  return null;
}
