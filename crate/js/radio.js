// Lokalradio, Pinnwand-Whiteboard, Lieferschein-Notizen (Hallen-Ereignisse, Humor).
// Zwei Radios (events_hall.glb p_radio): Pausenraum (spot_radio_break) und Büro (spot_radio_office); E schaltet aus → Sender 1 → 2 → 3 → aus.
//   Sender: 0 „Lagerwelle 88,4“ (Pop), 1 „Radio Gabelstapler 101,7“ (Country), 2 „Kanal Kai 93,1“ (Talk). Musik = Takte aus sfx_events.js (s_radiobar),
//   alle ~22 s Moderation als Untertitel (Nachrichten zu dem, was im Spiel passiert ist, Werbung, Geplauder) mit Jingle davor, nur in Hörweite.
//   Nachrichten-Schlange hx.radio.news (aus app.on: Gummihühner, Razzia, VIP, Einbruch, Katze, Stromausfall, Gewitter, Prüfung, Erfolge …).
//   „Zu laut“ (Ereignis loudRadio): jemand dreht das Pausenradio voll auf (Personal freut sich, Arbeit 5 % langsamer daneben); E dreht leiser.
// Whiteboard (p_whiteboard, spot_whiteboard): handgeschriebene Personal-Notizen (wechseln je Spielstunde, dazu Notizen zu Ereignissen).
// Lieferschein-Notizen: bei manchen Lieferungen eine kleine Meldung vom Absender.
import * as THREE from 'three';
import { hx, h01, seedOf, stat, note, sub, first, live, placeProp, pickOf } from './ev_common.js';

export const STATIONS = [{ f: '88,4', col: '#ffb347' }, { f: '101,7', col: '#d8c27a' }, { f: '93,1', col: '#7fc8ff' }];
const NEWS = { max: 5, gap: 22, hear: 8 };
const FB = { spot_radio_break: [-14.15, .76, 1.95, Math.PI / 2], spot_radio_office: [-15.5, 1.5, 10.1, Math.PI / 2], spot_whiteboard: [-15.88, .45, 1.25, Math.PI / 2] };   // Ersatz: über Mikrowelle/Kaffeemaschine, 80 % groß (WB_FB)
const WB_FB = .8;
const NOTES = 14, SLIPS = 8, ADS = 6, CHAT = 8;
const _v = new THREE.Vector3(), _q = new THREE.Quaternion();

export class Radio {
  constructor() { this.name = 'radio'; this.bars = 0; this.nextBar = 0; this.lcd = new Map(); }
  init(app) {
    this.app = app;
    app.hooks.push({ use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P) });
    app.on((n, d) => this._on(n, d));
    app.hallEvents?.register({ id: 'loudRadio', weight: 4, cooldown: 1200, when: c => app.staff.workers.length > 0 && !!this.st.break, start: c => this._loudStart(c), update: () => this._loudTick(), end: () => { const R = this.R; if (R) R.loud = 0; } });
    app.evRadio = this;
  }
  get H() { return hx(this.app); }
  get R() { const H = this.H; if (!H) return null; return H.radio || (H.radio = { on: { break: -1, office: -1 }, loud: 0, news: [], heard: 0, n: 0, last: 0 }); }
  get st() { return { break: this.rb, office: this.ro }; }
  _now() { return this.app.eco?.S.time ?? 0; }
  refresh() {
    const app = this.app; if (!app.world || !app.eco) return;
    this.rb = placeProp(app, 'radio', 'p_radio', 'spot_radio_break', FB.spot_radio_break); if (this.rb) this.rb.radio = 'break';
    this.ro = placeProp(app, 'radio', 'p_radio', 'spot_radio_office', FB.spot_radio_office); if (this.ro) this.ro.radio = 'office';
    this.wb = placeProp(app, 'whiteboard', 'p_whiteboard', 'spot_whiteboard', FB.spot_whiteboard);
    if (this.wb && app.world.spots.spot_whiteboard?.ud?.fallback) { this.wb.obj.scale.setScalar(WB_FB); this.wb.obj.updateMatrixWorld(true); }
    for (const st of [this.rb, this.ro]) if (st && !this.lcd.has(st)) this.lcd.set(st, this._lcd(st));
    if (this.wb && !this.board) this.board = this._boardMesh(this.wb);
    this.boardKey = null;
  }
  // ---------- Anzeige am Radio (LCD) und Whiteboard ----------
  _plane(st, mark, w, h, cw, ch) {
    const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch;
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }));
    const node = st.marks?.[mark];
    if (node) { st.obj.updateMatrixWorld(true); const M = this.app.world.markWorld(st, mark); m.position.copy(M.p); m.quaternion.copy(st.obj.quaternion); }
    else { m.position.copy(st.obj.position); m.quaternion.copy(st.obj.quaternion); }
    m.position.addScaledVector(_v.set(0, 0, 1).applyQuaternion(st.obj.quaternion), .004);
    this.app.scene.add(m); return { m, cv, g: cv.getContext('2d'), tex, key: null };
  }
  _lcd(st) { return this._plane(st, 'm_lcd', .1, .03, 200, 60); }
  _boardMesh(st) { const k = st.obj.scale.x; return this._plane(st, 'm_board', 1.08 * k, .62 * k, 1024, 588); }
  _drawLcd(L, txt, on) {
    if (L.key === txt + on) return; L.key = txt + on; const g = L.g, W = L.cv.width, Hh = L.cv.height;
    g.fillStyle = on ? '#2c3b1e' : '#101410'; g.fillRect(0, 0, W, Hh);
    if (on) { g.fillStyle = '#b6ff6a'; g.font = '700 40px "DIN Condensed","Barlow Condensed",monospace'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, W / 2, Hh / 2 + 2); }
    L.m.material.color.set(on ? 0xffffff : 0x666666); L.tex.needsUpdate = true;
  }
  _notes() {   // Whiteboard: 4 Notizen (Stunde) + bis zu 2 Ereignis-Notizen
    const app = this.app, t = app.t, hour = Math.floor(app.eco.S.time / 60 / 10), s = seedOf(app), out = [];
    const H = this.H, ev = [];
    if (H.cat?.st === 'adopted') ev.push(t('ev.wb.cat', { name: H.cat.name }));
    if (H.wrong?.st === 'here' || (H.st.chickensKept || 0) > 0) ev.push(t('ev.wb.chicken'));
    if (H.pig) ev.push(t('ev.wb.pigeons')); if (H.power?.out) ev.push(t('ev.wb.power')); if (H.inspLast) ev.push(t(H.inspLast.defects.length ? 'ev.wb.inspBad' : 'ev.wb.inspOk'));
    if (H.cake) ev.push(t('ev.wb.cake', { name: H.cake.name }));
    out.push(...ev.slice(0, 2));
    const used = new Set(); for (let i = 0; out.length < 5 && i < 20; i++) { const k = Math.floor(h01(s, hour, i) * NOTES); if (used.has(k)) continue; used.add(k); out.push(t('ev.wb.n' + k)); }
    return out;
  }
  _drawBoard() {
    const B = this.board; if (!B) return; const lines = this._notes(), key = lines.join('|') + this.app.getLang?.(); if (B.key === key) return; B.key = key;
    const g = B.g, W = B.cv.width, Hh = B.cv.height, cols = ['#1d3fb0', '#c0222b', '#167a3a', '#222', '#6a2aa8'];
    g.fillStyle = '#f4f5f2'; g.fillRect(0, 0, W, Hh);
    g.strokeStyle = 'rgba(120,130,140,.12)'; g.lineWidth = 3; for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(20 + i * 120, 30); g.lineTo(60 + i * 100, Hh - 40); g.stroke(); }   // Wischspuren
    g.font = '700 50px "Marker Felt","Chalkboard SE","Comic Sans MS",cursive'; g.fillStyle = '#c0222b'; g.textBaseline = 'top'; g.fillText(this.app.t('ev.wb.title'), 30, 20);
    g.beginPath(); g.moveTo(28, 78); g.lineTo(380, 74); g.strokeStyle = '#c0222b'; g.lineWidth = 4; g.stroke();
    g.font = '400 34px "Marker Felt","Chalkboard SE","Comic Sans MS",cursive';
    let y = 100;
    lines.forEach((l, i) => {
      g.fillStyle = cols[i % cols.length]; const words = String(l).split(' '); let line = '• ', first = true;
      for (const w of words) { const test = line + w + ' '; if (g.measureText(test).width > W - 80 && !first) { g.fillText(line, 34, y); y += 40; line = '  '; } line += w + ' '; first = false; }
      g.fillText(line, 34, y); y += 52;
    });
    // Magnete
    for (const [x, c] of [[W - 60, '#e0362c'], [W - 120, '#2d6fe0']]) { g.fillStyle = c; g.beginPath(); g.arc(x, 40, 14, 0, 7); g.fill(); }
    B.tex.needsUpdate = true;
  }
  // ---------- Nachrichten ----------
  _on(n, d) {
    const app = this.app, R = this.R; if (!R) return;
    const map = { wrongDelivery: 'chicken', wrongResolved: 'chicken2', raidStart: 'raid', raidDone: 'raid2', catAdopted: 'cat', powerOut: 'power', storm: d?.on ? 'storm' : null, inspection: d?.ok ? 'inspOk' : 'inspBad',
      truckStuck: 'stuck', pigeons: 'pigeons', snow: d?.on ? 'snow' : null, cake: 'cake', achievement: 'ach', lostDriver: 'lost', roofLeak: 'leak' };
    let k = map[n];
    if (!k && /^vip/i.test(n)) k = 'vip';
    if (!k && /burgl|breakin|einbruch|thief/i.test(n)) k = 'burglary';
    if (k) { R.news.push({ k, v: { name: d?.name || '', n: d?.n || 0 }, t: Math.round(this._now()) }); if (R.news.length > NEWS.max) R.news.shift(); }
    if (n === 'deliveryReady' && h01(d?.id || 0, 5) < .35) setTimeout(() => app.ui?.toast(app.t('ev.slip', { txt: app.t('ev.slip.' + Math.floor(h01(d?.id || 0, 6) * SLIPS)) }), 'info'), 2400);
  }
  // Moderation: Nachricht aus der Schlange, sonst Werbung/Geplauder
  _host(stn) {
    const app = this.app, t = app.t, R = this.R, i = R.n++;
    if (R.news.length && (stn === 2 || h01(i, 1) < .7)) { const N = R.news.shift(); return t('ev.news.' + N.k, N.v); }
    return h01(seedOf(app), i, 2) < .45 ? t('ev.ad.' + Math.floor(h01(i, 3) * ADS)) : t(`ev.chat.${stn}.${Math.floor(h01(i, 4) * CHAT)}`);
  }
  // ---------- Bedienung ----------
  _radioAt(ia) { const st = ia.tStation?.(); return st?.type === 'radio' ? st : null; }
  _use(ia) {
    const st = this._radioAt(ia); if (!st) return false;
    const app = this.app, R = this.R, k = st.radio || 'break';
    if (k === 'break' && R.loud) { R.loud = 0; app.ui?.toast(app.t('ev.radio.down'), 'info'); app.events('radioDown', {}); stat(app, 'radioDown'); app.hallEvents?.stop?.('loudRadio'); return true; }
    const cur = R.on[k] ?? -1, nx = cur >= 2 ? -1 : cur + 1; R.on[k] = nx;
    app.audio?.play(nx < 0 ? 'click' : 'static', { vol: .6 }); stat(app, 'radioSwitch');
    if (nx >= 0) { R.heard |= 1 << nx; R.last = this._now() - NEWS.gap + 4; app.ui?.toast(app.t('ev.radio.st', { name: app.t('ev.radio.name.' + nx), f: STATIONS[nx].f }), 'info'); first(app, 'radio'); }
    app.events('radio', { on: nx >= 0, st: nx }); return true;
  }
  _prompt(ia, P) {
    const st = this._radioAt(ia); if (!st) return false;
    const t = this.app.t, R = this.R, k = st.radio || 'break', cur = R.on[k] ?? -1;
    P.title = t('ev.radio.title'); P.sub = cur < 0 ? t('ev.radio.off') : t('ev.radio.name.' + cur) + ' · ' + STATIONS[cur].f + ' MHz' + (k === 'break' && R.loud ? ' · ' + t('ev.radio.loud') : '');
    P.keys.push(['E', k === 'break' && R.loud ? t('ev.radio.k.down') : cur >= 2 ? t('ev.radio.k.off') : cur < 0 ? t('ev.radio.k.on') : t('ev.radio.k.next')]); return true;
  }
  // läuft ein Radio in der Nähe von p? (ev_staff: Laune)
  onNear(p, r = 6) { const R = this.R; if (!R) return false; for (const [k, st] of [['break', this.rb], ['office', this.ro]]) if (st && (R.on[k] ?? -1) >= 0 && st.obj.position.distanceTo(_v.set(p.x, st.obj.position.y, p.z)) < r) return true; return false; }
  // ---------- „Zu laut“ ----------
  _loudStart(c) {
    const R = this.R; R.on.break = 1; R.loud = c.now; R.heard |= 2;
    if (live(this.app)) { this.app.ui?.toast(this.app.t('ev.radio.loudToast'), 'info'); const w = this.app.staff.workers[0]; if (w) this.app.evStaff?._say(w, this.app.t('ev.radio.loudSay'), 4); }
    this.app.events('loudRadio', {}); return true;
  }
  _loudTick() { const R = this.R; return !R?.loud || this._now() - R.loud > 100; }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app, R = this.R; if (!R || !app.eco) return;
    const now = this._now(), cam = app.camera.position;
    // nächstes laufendes Radio
    let best = null, bd = 1e9;
    for (const [k, st] of [['break', this.rb], ['office', this.ro]]) {
      if (!st) continue; const s = R.on[k] ?? -1, L = this.lcd.get(st);
      if (L) this._drawLcd(L, s >= 0 ? STATIONS[s].f : '', s >= 0 && !app.power?.out);
      if (s < 0 || app.power?.out) continue;
      const d = st.obj.position.distanceTo(cam); if (d < bd) { bd = d; best = { k, st, s }; }
    }
    this._drawBoard();
    if (!best || bd > 22 || app.paused || app.ui?.mode === 'menu') { this.nextBar = 0; this.heard = 0; return; }
    const loud = best.k === 'break' && R.loud ? 2.4 : 1, vol = Math.max(0, 1 - bd / 22) ** 1.5 * loud;
    this.heard = Math.min(1, vol * 2.5);   // audiodir.js: Hintergrundmusik weicht dem Radio
    // Musik: Takt für Takt (Dauer aus der Funktion), leise je Entfernung
    const at = performance.now() / 1000;
    if (at >= this.nextBar - .05) { const d = app.audio?.play?.('radiobar', { st: best.s, bar: this.bars++, vol }) || [1.8, 2, 2][best.s]; this.nextBar = at + (typeof d === 'number' ? d - .1 : 1.8); }
    // Moderation (nur in Hörweite)
    if (bd < NEWS.hear && now - R.last > NEWS.gap) {
      R.last = now; app.audio?.play('jingle', { st: best.s, vol: vol * .9 });
      const txt = this._host(best.s); setTimeout(() => sub(app, txt, { who: app.t('ev.radio.host.' + best.s), dur: 6, col: STATIONS[best.s].col }), 900);
      stat(app, 'radioHeard');
    }
  }
  clear() { this.nextBar = 0; }
  info() { const R = this.R || {}; return { on: R.on, loud: R.loud, news: (R.news || []).map(n => n.k), heard: R.heard, n: R.n, board: this.board?.key || null }; }
}
