// Lokalradio, Pinnwand-Whiteboard, Lieferschein-Notizen (Hallen-Ereignisse, Humor).
// Zwei Radios (events_hall.glb p_radio), anfangs im Pausenraum (spot_radio_break) und im Büro (spot_radio_office).
//   Leon 04.12.2026: Radio mit verschiedenen aktuellen Liedern, mitnehmen und woanders hinstellen, lauter/leiser, an/aus, Ton kommt aus dem Radio.
//   Bedienung (Blick aufs Radio): E an/aus · R nächster Sender · Mausrad (oder +/−) lauter/leiser · LMB mitnehmen (leere Hände).
//   Getragen: LMB abstellen (Geisterbild grün/rot, auf jeder ebenen, freien Fläche in Halle 1/2 und Labor), R dreht, RMB zurück an den alten Platz.
//   Zustand in hx.radio: on {break, office} (Sender oder -1), vol {…} (0–1), pos {…} ([x, y, z, ry], fehlt = Ausgangsplatz), sel {…} (zuletzt gehört).
//   Sender (radiomusic.js): 0 Lagerwelle (Pop) · 1 Radio Gabelstapler (Country) · 2 Kanal Kai (Talk) · 3 Beton FM (Hip-Hop) · 4 Rost & Riffs (Rock)
//     · 5 Neonwelle (Synthwave). Eigene, im Spiel erzeugte Lieder (je 4), laufen „live“ weiter, auch wenn niemand zuhört.
//   Raumklang ohne Leistungskosten: je Radio Gain (Entfernung 1/(1+(d/3,2)²)) → Stereo-Panorama (Richtung zur Kamera) → Halleffekt nach Entfernung;
//     Wand dazwischen (ein Strahl alle 0,25 s) → leiser + dumpfer. Erzeugt werden nur hörbare Sender; die Hintergrundmusik wird nahe am Radio leiser.
//   Bei Liedwechsel in Hörweite: Jingle + Moderation (Nachrichten zu dem, was im Spiel passiert ist, Werbung, Geplauder) + „Jetzt: Titel von Künstler“.
//   Nachrichten-Schlange hx.radio.news (aus app.on: Gummihühner, Razzia, VIP, Einbruch, Katze, Stromausfall, Gewitter, Prüfung, Erfolge …).
//   „Zu laut“ (Ereignis loudRadio): jemand dreht das Pausenradio voll auf (Personal freut sich, Arbeit 5 % langsamer daneben); E dreht leiser.
// Whiteboard (p_whiteboard, spot_whiteboard): handgeschriebene Personal-Notizen (wechseln je Spielstunde, dazu Notizen zu Ereignissen).
// Lieferschein-Notizen: bei manchen Lieferungen eine kleine Meldung vom Absender.
import * as THREE from 'three';
import * as A from './assets.js';
import { hx, h01, seedOf, stat, note, sub, first, live, placeProp, pickOf } from './ev_common.js';
import { STATIONS as MUSIC, STATION_N, TALK, Broadcast } from './radiomusic.js';
import { STYLE_AREAS } from './data.js';
import { G } from './physics.js';
import { fpify } from './hands.js';

export const STATIONS = MUSIC.map(s => ({ f: s.f, col: s.col }));
const NEWS = { max: 5, gap: 22, hear: 10 };
const FB = { spot_radio_break: [-13.9, .76, 3.18, 0], spot_radio_office: [-15.5, 1.5, 10.1, Math.PI / 2], spot_whiteboard: [-15.88, .45, 1.25, Math.PI / 2] };   // Ersatz: über Mikrowelle/Kaffeemaschine, 80 % groß (WB_FB)
const WB_FB = .8;
const NOTES = 14, SLIPS = 8, ADS = 6, CHAT = 8;
const KEYS = ['break', 'office'], HOME = { break: 'spot_radio_break', office: 'spot_radio_office' }, VOL0 = .6;
const RAYG = ((0xffff) << 16) | G.STATIC, QMASK = ((0xffff) << 16) | (G.STATIC | G.ITEM | G.CASE | G.TRUCK | G.PLAYER);
const SIZE = { hw: .2, hh: .12, hd: .066, cy: .16 };   // Prüfquader (Gehäuse 0,44 × 0,15 × 0,27 m, etwas kleiner)
const UP = new THREE.Vector3(0, 1, 0), ZA = new THREE.Vector3(0, 0, 1);
const _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion(), _cp = new THREE.Vector3(), _cd = new THREE.Vector3();
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));

export class Radio {
  constructor() { this.name = 'radio'; this.lcd = new Map(); this.radios = {}; this.ch = {}; this.carry = null; this.wacc = 0; this.bc = null; this.lvl = {}; }
  init(app) {
    this.app = app;
    app.hooks.push({ owner: 'radio', use: ia => this._use(ia), prompt: (ia, P) => this._prompt(ia, P), primary: ia => this._primary(ia), secondary: () => this._secondary(), key: (code, ia) => this._key(code, ia) });
    app.on((n, d) => this._on(n, d));
    app.hallEvents?.register({ id: 'loudRadio', weight: 4, cooldown: 1200, when: c => app.staff.workers.length > 0 && !!this.st.break, start: c => this._loudStart(c), update: () => this._loudTick(), end: () => { const R = this.R; if (R) R.loud = 0; } });
    addEventListener('wheel', e => { if (!app.player?.locked || app.hands?.inspecting || app.hdecor?.place) return; const k = this._volTarget(); if (!k) return; this.wacc += e.deltaY; if (Math.abs(this.wacc) >= 40) { this._vol(k, -Math.sign(this.wacc)); this.wacc = 0; } }, { passive: true });
    document.addEventListener('pointerlockchange', () => { if (!document.pointerLockElement && this.carry) { /* Menü/Esc: Radio bleibt in der Hand */ } });
    app.evRadio = this;
  }
  get H() { return hx(this.app); }
  get R() {
    const H = this.H; if (!H) return null; const R = H.radio || (H.radio = { on: { break: -1, office: -1 }, loud: 0, news: [], heard: 0, n: 0, last: 0 });
    R.vol ||= {}; R.pos ||= {}; R.sel ||= {}; return R;
  }
  get rb() { return this.radios.break || null; }
  get ro() { return this.radios.office || null; }
  get st() { return { break: this.rb, office: this.ro }; }
  _now() { return this.app.eco?.S.time ?? 0; }
  refresh() {
    const app = this.app; if (!app.world || !app.eco) return;
    this._sync();
    this.wb = placeProp(app, 'whiteboard', 'p_whiteboard', 'spot_whiteboard', FB.spot_whiteboard);
    if (this.wb && app.world.spots.spot_whiteboard?.ud?.fallback) { this.wb.obj.scale.setScalar(WB_FB); this.wb.obj.updateMatrixWorld(true); }
    if (this.wb && !this.board) this.board = this._boardMesh(this.wb);
    this.boardKey = null;
  }
  // ---------- Aufstellen ----------
  _home(k) {
    const W = this.app.world, sp = HOME[k], fb = FB[sp];
    if (!W.spots[sp] && fb) W.spots[sp] = { p: new THREE.Vector3(fb[0], fb[1], fb[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, fb[3] || 0), ud: { fallback: 1 } };
    const s = W.spots[sp]; return s ? [s.p.x, s.p.y, s.p.z, new THREE.Euler().setFromQuaternion(s.q, 'YXZ').y] : null;
  }
  _pose(k) { const p = this.R?.pos?.[k]; return Array.isArray(p) && p.length === 4 && p.every(Number.isFinite) ? p : this._home(k); }
  // Radios an ihren gespeicherten Platz (Laden, Neues Spiel, Koop: Zustand kommt vom Host); nur bei Abweichung neu aufstellen
  _sync() {
    const W = this.app.world; if (!W || !this.R) return;
    for (const k of KEYS) {
      if (this.carry?.k === k) continue;
      const P = this._pose(k); if (!P) continue; const st = this.radios[k];
      if (st && st.obj.parent && Math.abs(st.obj.position.x - P[0]) + Math.abs(st.obj.position.y - P[1]) + Math.abs(st.obj.position.z - P[2]) < 1e-3 && Math.abs(st.ry - P[3]) < 1e-3) continue;
      this._placeAt(k, P);
    }
  }
  _placeAt(k, P) {
    const app = this.app, W = app.world, name = 'rp_' + k, old = this.radios[k];
    if (old) this._remove(old);
    W.spots[name] = { p: new THREE.Vector3(P[0], P[1], P[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, P[3]), ud: {} };
    const st = W.place('radio', 'p_radio', name); if (!st) return null;
    st.obj.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
    st.radio = k; st.ry = P[3]; this.radios[k] = st; this.lcd.set(st, this._lcd(st)); this._dial(st, this.R.on[k] ?? -1);
    app._evNavDirty = true; return st;
  }
  _remove(st) {
    this.app.world.unplace(st); const L = this.lcd.get(st); if (L) { L.tex.dispose(); L.m.geometry.dispose(); L.m.material.dispose(); this.lcd.delete(st); }
    for (const k of KEYS) if (this.radios[k] === st) this.radios[k] = null;
    this.app._evNavDirty = true;
  }
  _dial(st, s) { const g = st?.parts?.dial; if (!g) return; g.quaternion.copy(g.userData.rest).multiply(_q.setFromAxisAngle(ZA, -(s + 1) * .75)); }
  // ---------- Anzeige am Radio (LCD) und Whiteboard ----------
  _plane(st, mark, w, h, cw, ch) {
    const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch;
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }));
    const node = st.marks?.[mark];
    if (node) { st.obj.updateMatrixWorld(true); const M = this.app.world.markWorld(st, mark); m.position.copy(M.p); m.quaternion.copy(st.obj.quaternion); }
    else { m.position.copy(st.obj.position); m.quaternion.copy(st.obj.quaternion); }
    m.position.addScaledVector(_v.set(0, 0, 1).applyQuaternion(st.obj.quaternion), .004);
    this.app.scene.add(m); return { m, cv, g: cv.getContext('2d'), tex, key: null };
  }
  // Display als Kind des Radios (wandert beim Umstellen mit)
  _lcd(st) {
    const cv = document.createElement('canvas'); cv.width = 200; cv.height = 60;
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(.1, .03), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, polygonOffset: true, polygonOffsetFactor: -2 }));
    const node = st.marks?.m_lcd; if (node) m.position.copy(node.p); m.position.z += .004; st.obj.add(m);
    return { m, cv, g: cv.getContext('2d'), tex, key: null };
  }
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
    if (R.news.length && (stn === TALK || h01(i, 1) < .7)) { const N = R.news.shift(); return t('ev.news.' + N.k, N.v); }
    return h01(seedOf(app), i, 2) < .45 ? t('ev.ad.' + Math.floor(h01(i, 3) * ADS)) : t(`ev.chat.${stn}.${Math.floor(h01(i, 4) * CHAT)}`);
  }
  _song(s) { const x = this.bc?.now(s) || MUSIC[s].list[0]; return x; }
  _stName(s) { return this.app.t('ev.radio.name.' + s) + ' · ' + STATIONS[s].f + ' MHz'; }
  // ---------- Bedienung ----------
  _radioAt(ia) { const st = ia?.tStation?.(); return st?.type === 'radio' ? st : null; }
  _volTarget() { if (this.carry) return this.carry.k; const st = this._radioAt(this.app.interact); return st?.radio || null; }
  _vol(k, dir) {
    const R = this.R, v0 = R.vol[k] ?? VOL0, v = clamp(Math.round((v0 + dir * .1) * 10) / 10, 0, 1); if (v === v0) return;
    R.vol[k] = v; this.app.audio?.play('click', { vol: .4 }); stat(this.app, 'radioSwitch');
    if (v > 0 && (R.on[k] ?? -1) < 0) this._power(k, true);
  }
  _power(k, on) {
    const app = this.app, R = this.R;
    if (on) { const s = clamp(R.sel[k] ?? 0, 0, STATION_N - 1); R.on[k] = s; if ((R.vol[k] ?? VOL0) <= 0) R.vol[k] = .3; this._tuned(k, s); }
    else { R.on[k] = -1; app.audio?.play('click', { vol: .6 }); app.events('radio', { on: false, st: -1 }); }
    this._dial(this.radios[k], R.on[k]); stat(app, 'radioSwitch');
  }
  _next(k) { const R = this.R, s = ((R.on[k] ?? -1) + 1) % STATION_N; R.on[k] = s; this._tuned(k, s); this._dial(this.radios[k], s); stat(this.app, 'radioSwitch'); }
  _tuned(k, s) {
    const app = this.app, R = this.R; R.sel[k] = s; R.heard |= 1 << s; R.last = this._now() - NEWS.gap + 4;
    app.audio?.play('static', { vol: .6 });
    const x = this._song(s); app.ui?.toast(this._stName(s) + (s === TALK ? '' : ' · ♪ ' + app.t('ev.radio.song', { t: x.t, a: x.a })), 'info');
    first(app, 'radio'); app.events('radio', { on: true, st: s });
  }
  _use(ia) {
    if (this.carry) { const k = this.carry.k; this._power(k, (this.R.on[k] ?? -1) < 0); return true; }
    const st = this._radioAt(ia); if (!st) return false;
    const app = this.app, R = this.R, k = st.radio || 'break';
    if (k === 'break' && R.loud) { R.loud = 0; app.ui?.toast(app.t('ev.radio.down'), 'info'); app.events('radioDown', {}); stat(app, 'radioDown'); app.hallEvents?.stop?.('loudRadio'); return true; }
    this._power(k, (R.on[k] ?? -1) < 0); return true;
  }
  _key(code, ia) {
    const up = code === 'Equal' || code === 'NumpadAdd' || code === 'BracketRight', down = code === 'Minus' || code === 'NumpadSubtract' || code === 'Slash';
    if (this.carry) {
      if (code === 'KeyR') { this.carry.rot += Math.PI / 12; return true; }
      if (up || down) { this._vol(this.carry.k, up ? 1 : -1); return true; }
      return code === 'KeyG' || code === 'KeyQ' || code === 'KeyT' || code === 'KeyF';   // nichts anderes in den Händen
    }
    const st = this._radioAt(ia); if (!st) return false; const k = st.radio;
    if (code === 'KeyR' && (this.R.on[k] ?? -1) >= 0 && !this.app.defense?.gun?.(ia)) { this._next(k); return true; }
    if (up || down) { this._vol(k, up ? 1 : -1); return true; }
    return false;
  }
  _canTake(ia) { return !this.app.coop?.guest && !ia.handCount() && !ia.carry && !this.app.tote?.carry; }
  _primary(ia) {
    if (this.carry) { this._put(); return true; }
    const st = this._radioAt(ia); if (!st || !this._canTake(ia)) return false;
    this._take(st.radio); return true;
  }
  _secondary() { if (!this.carry) return false; this._cancel(); this.app.audio?.play('put'); return true; }
  _prompt(ia, P) {
    const t = this.app.t, R = this.R; if (!R) return false;
    const volTxt = k => t('ev.radio.vol', { n: Math.round((R.vol[k] ?? VOL0) * 100) });
    const playing = k => { const s = R.on[k] ?? -1; if (s < 0) return t('ev.radio.off'); const x = this._song(s); return this._stName(s) + (s === TALK ? '' : ' · ♪ ' + t('ev.radio.song', { t: x.t, a: x.a })); };
    if (this.carry) {
      const C = this.carry, k = C.k; P.title = t('ev.radio.title');
      P.sub = (C.res.ok ? t('ev.radio.putHere') : t('ev.radio.err.' + C.res.err)) + ' · ' + playing(k) + ' · ' + volTxt(k);
      P.keys.push(['LMB', t('ev.radio.k.put')], ['R', t('ev.radio.k.rot')], ['E', (R.on[k] ?? -1) < 0 ? t('ev.radio.k.on') : t('ev.radio.k.off')], [t('ev.radio.wheel'), t('ev.radio.k.vol')], ['RMB', t('ev.radio.k.back')]);
      return true;
    }
    const st = this._radioAt(ia); if (!st) return false;
    const k = st.radio || 'break', cur = R.on[k] ?? -1, loud = k === 'break' && R.loud;
    P.title = t('ev.radio.title'); P.sub = playing(k) + (cur >= 0 ? ' · ' + volTxt(k) : '') + (loud ? ' · ' + t('ev.radio.loud') : '');
    P.keys.push(['E', loud ? t('ev.radio.k.down') : cur < 0 ? t('ev.radio.k.on') : t('ev.radio.k.off')]);
    if (cur >= 0) P.keys.push(['R', t('ev.radio.k.next')]);
    P.keys.push([t('ev.radio.wheel'), t('ev.radio.k.vol')]);
    if (this._canTake(ia)) P.keys.push(['LMB', t('ev.radio.k.take')]);
    return true;
  }
  // ---------- Mitnehmen / Abstellen ----------
  _model(ghost) {
    const W = this.app.world, g = W._meshOf('p_radio'); if (!g) return null; const r = A.tpl('p_radio');
    if (r) for (const [, node] of Object.entries(A.partNodes('p_radio'))) { const pg = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld); m.decompose(pg.position, pg.quaternion, pg.scale); g.add(pg); }
    if (ghost) g.traverse(o => { if (o.isMesh) { o.material = this.ghostMat[0]; o.castShadow = false; o.receiveShadow = false; } });
    return g;
  }
  _take(k) {
    const app = this.app, st = this.radios[k]; if (!st) return;
    this.ghostMat ||= ['#46e07a', '#ff4a3d'].map(c => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: .38, depthWrite: false }));
    this._remove(st);
    const view = this._model(false), ghost = this._model(true); if (!view || !ghost) { this._sync(); return; }
    fpify(view); view.position.set(.3, -.42, -.62); view.rotation.set(.3, -.5, 0, 'YXZ'); view.scale.setScalar(.75); app.camera.add(view);
    ghost.visible = false; ghost.name = 'radio_ghost'; app.scene.add(ghost);
    this.carry = { k, view, ghost, rot: 0, res: { ok: false, err: 'aim' }, pos: null, ry: 0 };
    app.audio?.play('pick'); app.events('radioTake', { k });
  }
  _drop() { const C = this.carry; if (!C) return; C.view.parent?.remove(C.view); C.ghost.parent?.remove(C.ghost); this.carry = null; }
  _cancel() { this._drop(); this._sync(); }
  _put() {
    const C = this.carry, app = this.app; if (!C) return;
    if (!C.res.ok || !C.pos) { app.audio?.play('deny'); app.ui?.toast(app.t('ev.radio.err.' + (C.res.err || 'aim')), 'bad'); return; }
    const k = C.k, P = [+C.pos.x.toFixed(3), +C.pos.y.toFixed(3), +C.pos.z.toFixed(3), +C.ry.toFixed(4)];
    this.R.pos[k] = P; this._drop(); this._placeAt(k, P);
    app.audio?.play('put'); app.events('radioMoved', { k, p: P }); stat(app, 'radioMoved');
  }
  _areaOk(p) {
    for (const [a, B] of Object.entries(STYLE_AREAS)) { const [lo, hi] = B.box; if (p.x >= lo[0] && p.x <= hi[0] && p.z >= lo[2] && p.z <= hi[2] && p.y >= lo[1] - .1 && p.y <= hi[1] - .3) return this.app.custom?.open ? this.app.custom.open(a) : true; }
    return false;
  }
  // Platz prüfen: Bereich, frei (Welt, Ware, Kisten, Spieler), steht ganz auf (4 Ecken), auf dem Boden nicht vor Türen/Arbeitsplätzen
  check(p, ry) {
    const app = this.app, ph = app.phys; if (![p.x, p.y, p.z, ry].every(Number.isFinite)) return { ok: false, err: 'aim' };
    if (!this._areaOk(p)) return { ok: false, err: 'area' };
    _q.setFromAxisAngle(UP, ry); let hit = null;
    ph.world.intersectionsWithShape({ x: p.x, y: p.y + SIZE.cy, z: p.z }, { x: _q.x, y: _q.y, z: _q.z, w: _q.w }, new ph.R.Cuboid(SIZE.hw, SIZE.hh, SIZE.hd), c => { hit = ph.owner.get(c.handle) || { type: 'world' }; return false; },
      undefined, QMASK, undefined, undefined, c => !c.isSensor());
    if (hit) return { ok: false, err: hit.type === 'player' || hit.type === 'mate' ? 'player' : 'blocked' };
    for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      _v.set(sx * .17, .08, sz * .05).applyQuaternion(_q).add(p);
      const h = ph.ray(_v, _w.set(0, -1, 0), .16, RAYG); if (!h || h.toi > .12) return { ok: false, err: 'edge' };
    }
    if (p.y < .3) for (const [n, s] of Object.entries(app.world?.spots || {})) if (/^(spot_|nav_)/.test(n) && Math.abs(s.p.y - p.y) < 1.5 && Math.hypot(s.p.x - p.x, s.p.z - p.z) < .7) return { ok: false, err: 'path' };
    return { ok: true };
  }
  _ghostFrame() {
    const C = this.carry, app = this.app, cam = app.camera;
    cam.getWorldPosition(_cp); cam.getWorldDirection(_cd);
    const hit = app.phys.ray(_cp, _cd, 4.5, RAYG); C.pos = null;
    if (hit && hit.normal.y > .75) { C.pos = hit.point.clone(); C.ry = Math.atan2(_cp.x - C.pos.x, _cp.z - C.pos.z) + C.rot; }
    C.res = C.pos ? this.check(C.pos, C.ry) : { ok: false, err: 'aim' };
    C.ghost.visible = !!C.pos;
    if (C.pos) { C.ghost.position.copy(C.pos); C.ghost.rotation.set(0, C.ry, 0); const m = this.ghostMat[C.res.ok ? 0 : 1]; C.ghost.traverse(o => { if (o.isMesh) o.material = m; }); }
  }
  // läuft ein Radio in der Nähe von p? (ev_staff: Laune)
  onNear(p, r = 6) { const R = this.R; if (!R) return false; for (const k of KEYS) { const q = this._srcPos(k); if (q && (R.on[k] ?? -1) >= 0 && Math.hypot(q.x - p.x, q.z - p.z) < r) return true; } return false; }
  // ---------- „Zu laut“ ----------
  _loudStart(c) {
    const R = this.R; R.on.break = 1; R.sel.break = 1; R.loud = c.now; R.heard |= 2; this._dial(this.rb, 1);
    if (live(this.app)) { this.app.ui?.toast(this.app.t('ev.radio.loudToast'), 'info'); const w = this.app.staff.workers[0]; if (w) this.app.evStaff?._say(w, this.app.t('ev.radio.loudSay'), 4); }
    this.app.events('loudRadio', {}); return true;
  }
  _loudTick() { const R = this.R; return !R?.loud || this._now() - R.loud > 100; }
  // ---------- Klang ----------
  _srcPos(k, out = new THREE.Vector3()) {
    if (this.carry?.k === k) { const cam = this.app.camera; cam.getWorldPosition(out); return out.addScaledVector(cam.getWorldDirection(_w), .45).add(_w.set(0, -.3, 0)); }
    const st = this.radios[k]; if (!st) return null; return out.copy(st.obj.position).add(_w.set(0, .15, 0));
  }
  // Kette je Radio: Eingang (Sender) → Tiefpass (Wand) → Lautstärke (Entfernung) → Panorama → Effekte; dazu Hallanteil
  _chain(k) {
    const au = this.app.audio, c = au?.ctx; if (!c || !au.sfx) return null; if (this.ch[k]) return this.ch[k];
    const inp = c.createGain(), lpf = c.createBiquadFilter(), g = c.createGain(), pan = c.createStereoPanner(), wet = c.createGain();
    lpf.type = 'lowpass'; lpf.frequency.value = 16000; g.gain.value = 0; wet.gain.value = 0;
    inp.connect(lpf); lpf.connect(g); g.connect(pan); pan.connect(au.sfx); g.connect(wet); if (au.verb) wet.connect(au.verb);
    return (this.ch[k] = { inp, lpf, g, pan, wet, s: -1, occ: 1, occT: 0, gain: 0 });
  }
  _tune(C, s) {
    if (C.s === s) return;
    if (C.s >= 0) try { this.bc.out(C.s).disconnect(C.inp); } catch (e) { /* schon getrennt */ }
    if (s >= 0) this.bc.out(s).connect(C.inp);
    C.s = s;
  }
  _sound(dt) {
    const app = this.app, R = this.R, au = app.audio, c = au?.ctx;
    if (!c || c.state !== 'running') { this.bc?.advance(dt); this.heard = 0; return; }
    if (!this.bc) this.bc = new Broadcast(c, au.noiseBuf);
    const bc = this.bc; bc.advance(dt);
    const cam = app.camera; cam.getWorldPosition(_cp); cam.updateMatrixWorld();
    const quiet = app.paused || app.ui?.mode === 'menu' || !!app.power?.out || !app.started;
    const need = new Map(); let duck = 0; const now = c.currentTime;
    for (const k of KEYS) {
      const C = this._chain(k); if (!C) continue;
      const s = R.on[k] ?? -1, p = this._srcPos(k, _v);
      let gain = 0, d = 99;
      if (p && s >= 0 && !quiet) {
        d = p.distanceTo(_cp);
        if (this.carry?.k === k) C.occ = 1;
        else if ((C.occT -= dt) <= 0) {   // Wand dazwischen? (ein Strahl alle 0,25 s)
          C.occT = .25; const L = Math.max(0, d - .35); _w.copy(p).sub(_cp).normalize();
          const st = this.radios[k], h = L > .2 ? app.phys.ray(_cp, _w, L, RAYG, null, own => own !== st) : null; C.occ = h ? .35 : 1;
        }
        gain = d > 26 ? 0 : (R.vol[k] ?? VOL0) * C.occ * (k === 'break' && R.loud ? 2 : 1) / (1 + (d / 3.2) ** 2);
      }
      this._tune(C, gain > .002 ? s : (C.gain > .002 ? C.s : -1));
      C.g.gain.setTargetAtTime(gain, now, .08); C.gain = gain;
      C.lpf.frequency.setTargetAtTime(C.occ < 1 ? 1100 : 16000, now, .15);
      if (p && gain > 0) {
        _w.copy(p).applyMatrix4(cam.matrixWorldInverse); const pan = this.carry?.k === k ? 0 : clamp(_w.x / Math.max(.8, Math.hypot(_w.x, _w.z)), -1, 1) * .75;
        C.pan.pan.setTargetAtTime(pan, now, .08); C.wet.gain.setTargetAtTime(Math.min(.6, d / 18) * gain, now, .1);
      }
      if (gain < .006) gain = 0;   // unhörbar leise → nicht erzeugen
      if (gain > .002) { need.set(s, Math.min(need.get(s) ?? 99, d)); duck = Math.max(duck, gain * 1.8); }
      this.lvl[k] = gain;
    }
    for (let s = 0; s < STATION_N; s++) {
      if (!need.has(s)) { bc.stop(s); continue; }
      const ev = bc.pump(s); if (ev && !ev.tune) this._newSong(ev, need.get(s));
    }
    this.heard = Math.min(1, duck * 1.2);   // audiodir.js → music.near(): Hintergrundmusik weicht dem Radio
    // Talk: Moderation alle NEWS.gap s in Hörweite
    if (need.has(TALK) && need.get(TALK) < NEWS.hear && this._now() - R.last > NEWS.gap) { R.last = this._now(); this._say(TALK, null); }
  }
  _newSong(ev, d) {
    if (d > NEWS.hear || ev.s === TALK) return;
    this._say(ev.s, ev.song);
  }
  _say(s, song) {
    const app = this.app, R = this.R; R.last = this._now();
    const k = KEYS.reduce((a, x) => (this.lvl[x] || 0) > (this.lvl[a] || 0) ? x : a, KEYS[0]);
    app.audio?.play('jingle', { st: s, vol: clamp((this.lvl[k] || .3) * 1.6, .1, 1) });
    let txt = this._host(s); if (song) txt += ' — ' + app.t('ev.radio.now', { t: song.t, a: song.a });
    setTimeout(() => sub(app, txt, { who: app.t('ev.radio.host.' + s), dur: 6, col: STATIONS[s].col }), 900);
    stat(app, 'radioHeard');
  }
  // ---------- pro Bild ----------
  frame(dt) {
    const app = this.app, R = this.R; if (!R || !app.eco) return;
    if (!this.carry) this._sync(); else this._ghostFrame();
    for (const k of KEYS) { const st = this.radios[k], L = st && this.lcd.get(st), s = R.on[k] ?? -1; if (L) this._drawLcd(L, s >= 0 ? STATIONS[s].f : '', s >= 0 && !app.power?.out); }
    this._drawBoard();
    this._sound(dt);
  }
  clear() { this._drop(); for (let s = 0; s < STATION_N; s++) this.bc?.stop(s); for (const C of Object.values(this.ch)) C.g.gain.value = 0; }
  info() {
    const R = this.R || {};
    return { on: R.on, vol: R.vol, pos: R.pos, loud: R.loud, news: (R.news || []).map(n => n.k), heard: R.heard, n: R.n, board: this.board?.key || null, carry: this.carry?.k || null, lvl: { ...this.lvl },
      playing: [...Array(STATION_N).keys()].filter(s => this.bc?.cur[s]), song: Object.fromEntries(KEYS.map(k => [k, (R.on?.[k] ?? -1) >= 0 ? this._song(R.on[k]).t : null])) };
  }
}
