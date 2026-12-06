// Koop: Raum mit Code öffnen/beitreten, zusammen spielen. Lobby, Verbindung und Mitspieler-Figuren hier, gemeinsame Welt in coopsync.js.
// Host-Modell: Die Welt gehört dem Host (sein Spielstand, sein Autosave, seine Physik). Ein Gast bekommt beim Beitreten den Stand des Hosts
// (app.snapshot), danach laufend die Änderungen; seine Aktionen führt der Host aus. Der Gast speichert nie (app.coopLock).
// Netz: PeerJS (WebRTC direkt Browser↔Browser, Vermittlung über den öffentlichen PeerJS-Server) oder – für Tests/zwei Tabs –
// BroadcastChannel (?net=local bzw. app.coop.net = 'local'). Nachrichten als JSON-Text, große (Spielstand) in Stücken.
// Protokoll (Gast ↔ Host, der Host verteilt weiter):
//   Gast→Host hello {name, look, v} · Host→Gast welcome {id, snap, spawn, players, code} | reject {why}
//   join {id, name, look} · leave {id} · p {i, p, y, a, k} (Lage, 15/s in Bewegung, sonst 2/s = Lebenszeichen; k = Staplertasten des Gasts)
//   s {time, money, xp} (Host, 1/s) · world {snap} (Host hat anderen Stand geladen) · end (Host schließt) · bye (Gast geht)
//   pq {s} → pr {s}: Laufzeit messen (alle 2 s, beide Richtungen); der Host schickt die Werte der Gäste mit „s“ (r {id: ms}) · mk: Markierung (coopmark.js)
//   hb {away} (1/s per Timer, solange keine Bilder laufen: Tab im Hintergrund – sonst Zeitüberschreitung; away = Host/Gast gerade weg)
// Verbindung weg (Gast): _reconnect versucht 3× neu beizutreten (gleicher Name → Host ersetzt die hängende Verbindung, alter Platz).
//   gemeinsame Welt: w / a / rpc / rpcR / toast / sfx / tk / lt – siehe coopsync.js
// Speichern (Host): mods.coop.players[name] = {p, yaw} – kommt ein Gast wieder, steht er da, wo er aufgehört hat.
// Koop-Kopie (Gast): beim Verlassen auf Wunsch der gespiegelte Stand als eigener Platz „Koop-Kopie“ (save.js 'coop') – solo weiterspielbar.
import * as THREE from 'three';
import { makePerson, placePerson, removePerson } from './people.js';
import { G, GROUPS } from './physics.js';
import { SAVE_VERSION } from './data.js';
import { Sync, keyBits, fromBits } from './coopsync.js';
import * as SAVE from './save.js';

export const PROTO = 2, MAX_GUESTS = 3, LOOKS = 6;
const PEER_URL = 'https://cdn.jsdelivr.net/npm/peerjs@1.5.4/+esm', PREFIX = 'crate-caliber-';
const LAGGY = 300;   // ms: ab hier „Verbindung wackelt“
const CODE_ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', CHUNK = 15000, TIMEOUT = 25, SEND_MOVE = 1 / 15, SEND_IDLE = .5;
// Farbpunkt je Figur (people.glb f_cust_0..5: grauer Jogger, Lederjacke, blauer Trainingsanzug, Anzug mit roter Krawatte, Ockerjacke, hellblaue Jacke)
export const LOOK_COL = ['#8b9098', '#5d5450', '#2f5fc0', '#a3242e', '#c8822e', '#6aa2dc'];
// Simulations-Module, die beim Gast ruhen: alles, was die Welt verändert, rechnet der Host (Ergebnis kommt über coopsync.js)
const GUEST_SKIP = new Set(['vehicles', 'automation', 'staff', 'lab', 'shop', 'police', 'tote']);
const GUEST_KEYS = new Set(['KeyE', 'KeyG', 'KeyQ', 'KeyF', 'KeyT', 'KeyL', 'KeyM']);   // M: Holzkiste für den Ankauf markieren (woodcrate.js)
const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const newCode = () => Array.from({ length: 5 }, () => CODE_ABC[Math.floor(Math.random() * CODE_ABC.length)]).join('');
export const cleanCode = s => String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').replace(/[IO01]/g, c => ({ I: 'J', O: '0', 0: 'Q', 1: 'L' }[c] || c)).slice(0, 5);
const cleanName = s => String(s || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 16);

// ---------------------------------------------------------------------------
// Verbindungen: beide Netze liefern dieselbe Schnittstelle
//   host(code) · join(code) · send(id, text) · close(id?) · Rückrufe onOpen(id) · onText(id, text) · onClose(id)
// ---------------------------------------------------------------------------
class PeerNet {
  async _lib() { if (!PeerNet.lib) PeerNet.lib = (await import(PEER_URL)).Peer; return PeerNet.lib; }
  async host(code) {
    const Peer = await this._lib(); this.conns = new Map(); this.n = 0;
    await new Promise((res, rej) => {
      let up = false; const p = this.peer = new Peer(PREFIX + code, { debug: 0 });
      p.on('open', () => { up = true; res(); });
      p.on('error', e => { if (!up) { p.destroy(); rej(new Error(e.type === 'unavailable-id' ? 'taken' : 'net')); } });
      p.on('disconnected', () => { if (up && !p.destroyed) p.reconnect(); });   // Vermittlung weg: bestehende Verbindungen laufen weiter
      p.on('connection', c => {
        c.on('open', () => { const id = ++this.n; this.conns.set(id, c); c.on('data', d => this.onText?.(id, d)); c.on('close', () => { if (this.conns.delete(id)) this.onClose?.(id); }); this.onOpen?.(id); });
      });
    });
  }
  async join(code) {
    const Peer = await this._lib(); this.conns = new Map();
    await new Promise((res, rej) => {
      let up = false; const p = this.peer = new Peer({ debug: 0 });
      const fail = why => { if (up) return; up = true; clearTimeout(to); p.destroy(); rej(new Error(why)); };
      const to = setTimeout(() => fail('timeout'), 15000);
      p.on('error', e => { if (!up) fail(e.type === 'peer-unavailable' ? 'notfound' : 'net'); else if (e.type === 'peer-unavailable') this.onClose?.(0); });
      p.on('open', () => {
        const c = p.connect(PREFIX + code, { reliable: true, serialization: 'raw' });
        c.on('open', () => { if (up) return; up = true; clearTimeout(to); this.conns.set(0, c); c.on('data', d => this.onText?.(0, d)); c.on('close', () => { if (this.conns.delete(0)) this.onClose?.(0); }); res(); });
      });
    });
  }
  send(id, s) { const c = this.conns?.get(id); if (c?.open) try { c.send(s); } catch (e) { /* Kanal zu */ } }
  close(id) {
    if (id != null) { const c = this.conns.get(id); this.conns.delete(id); c?.close(); return; }
    for (const c of this.conns?.values() || []) try { c.close(); } catch (e) { /* egal */ }
    this.conns?.clear(); setTimeout(() => this.peer?.destroy(), 300);
  }
}
// Zwei Tabs im selben Browser (Tests, Ausprobieren ohne Internet)
class LocalNet {
  host(code) {
    this.ch = new BroadcastChannel('crate-coop-' + code); this.conns = new Map(); this.n = 0; this.me = 'host';
    this.ch.onmessage = ({ data: m }) => {
      if (m.to !== 'host') return;
      if (m.k === 'open') { const id = ++this.n; this.conns.set(id, m.from); this.ch.postMessage({ k: 'ok', to: m.from }); this.onOpen?.(id); return; }
      const id = [...this.conns].find(([, tok]) => tok === m.from)?.[0]; if (id == null) return;
      if (m.k === 'msg') this.onText?.(id, m.d); else if (m.k === 'close') { this.conns.delete(id); this.onClose?.(id); }
    };
    return Promise.resolve();
  }
  join(code) {
    this.ch = new BroadcastChannel('crate-coop-' + code); this.conns = new Map(); this.me = 'g' + Math.random().toString(36).slice(2);
    return new Promise((res, rej) => {
      const to = setTimeout(() => { this.ch.close(); rej(new Error('notfound')); }, 3000);
      this.ch.onmessage = ({ data: m }) => {
        if (m.to !== this.me) return;
        if (m.k === 'ok') { clearTimeout(to); this.conns.set(0, 'host'); res(); }
        else if (m.k === 'msg') this.onText?.(0, m.d); else if (m.k === 'close') { this.conns.delete(0); this.onClose?.(0); }
      };
      this.ch.postMessage({ k: 'open', from: this.me, to: 'host' });
    });
  }
  send(id, s) { const to = this.conns?.get(id); if (to) this.ch.postMessage({ k: 'msg', from: this.me, to, d: s }); }
  close(id) {
    const ids = id != null ? [id] : [...(this.conns?.keys() || [])];
    for (const i of ids) { const to = this.conns.get(i); if (to) this.ch.postMessage({ k: 'close', from: this.me, to }); this.conns.delete(i); }
    if (id == null) setTimeout(() => this.ch?.close(), 50);
  }
}

// ---------------------------------------------------------------------------
export class Coop {
  constructor() {
    this.name = 'coop'; this.role = null; this.code = ''; this.status = ''; this.err = ''; this.players = new Map();   // id → {id, name, look, w, tag, body, tgt, seen}
    this.known = {}; this.myId = 0; this.sendT = 0; this.syncT = 0; this.last = null; this.parts = new Map(); this.net = null;
    this.mode = new URLSearchParams(location.search).get('net') === 'local' ? 'local' : 'peer';
  }
  get guest() { return this.role === 'guest'; }
  get host() { return this.role === 'host'; }
  get active() { return !!this.role; }
  init(app) {
    this.app = app;
    const s = app.settings;
    if (!s.coopName) s.coopName = (app.getLang() === 'de' ? 'Spieler ' : 'Player ') + (10 + Math.floor(Math.random() * 90));
    if (!(s.coopLook >= 0)) s.coopLook = Math.floor(Math.random() * LOOKS);
    this.sync = new Sync(this);
    // Gast: Aktionen gehen an den Host (Haken ganz vorn, damit Stapler/Labor/Knopf nicht vorher lokal greifen)
    app.hooks.unshift({ owner: 'coop',
      primary: ia => this.guest && (this._predict(() => this.sync.predictPick(ia)), this.sync.send('primary'), true),     // Vorhersage: sofort in der Hand
      secondary: ia => this.guest && (this._predict(() => this.sync.predictPut(ia)), this.sync.send('secondary'), true),  // Vorhersage: sofort aus der Hand
      use: ia => this.guest && (this._guestUse(ia) || (this.sync.send('key', 'KeyE'), true)),
      key: (code, ia) => {
        if (!this.guest) return false;
        const L = app.lab; if (code === 'Space' && L?.mini?.type === 'reactor' && L._near(L.mini.st, 3.2)) { this.sync.send('key', code); return true; }   // Reaktor: gegensteuern
        if (!GUEST_KEYS.has(code)) return false; if (code === 'KeyE' && this._guestUse(ia)) return true;
        if (code === 'KeyF' && !ia.carry) { const top = ia.hand[ia.hand.length - 1]; if (top?.key.startsWith('f:')) app.hands?._eatStart?.({ id: top.key.slice(2), aid: app.consume?.myAid?.() ?? 0 }); }   // Verzehren: eigene Handbewegung sofort (der Host rechnet)
        this.sync.send('key', code); return true;
      },
    });
    app.on((name, d) => {
      if (!this.host) return;
      // Host lädt einen anderen Stand → Gäste bekommen ihn auch
      if (name === 'newGame' || name === 'imported' || (name === 'loaded' && d?.slot)) { this._toAll({ t: 'world', snap: app.snapshot() }); this.sync.resetSent(); }
      // Meldungen der Wirtschaft auch bei den Gästen (in ihrer Sprache)
      else if (name === 'deliveryReady') this._toAll({ t: 'tk', k: 'toast.delivery', kind: 'info', s: 'bell' });
      else if (name === 'paid') this._toAll({ t: 'tk', k: 'toast.paid', v: { n: Math.round(d?.pay || 0) }, kind: 'money', s: 'cash' });
      else if (name === 'buyerPaid') this._toAll({ t: 'tk', k: 'toast.buyerPaid', v: { n: Math.round(d?.pay || 0) }, kind: 'money', s: 'cash' });
      else if (name === 'levelUp') this._toAll({ t: 'tk', k: 'toast.level', v: { n: d?.level }, kind: 'level', s: 'level' });
      // Ausbau sofort an die Gäste (Wirtschaft + neue Fahrzeuge/Stationen in einer Nachricht, nicht erst mit dem nächsten Wirtschafts-Takt)
      else if (name === 'upgrade' && [...this.players.values()].some(P => P.name)) this.sync.hostTick(0, true);
    });
    addEventListener('pagehide', () => { if (this.active) this.leave('quiet'); });
    // Lebenszeichen unabhängig von der Bildschleife: requestAnimationFrame steht in Hintergrund-Tabs still (Alt-Tab zu Discord …) –
    // vorher kam dann nach 10 s nichts mehr an und der Mitspieler flog raus. Timer laufen im Hintergrund weiter (≥ 1×/s).
    setInterval(() => this._beat(false), 1000);
    document.addEventListener('visibilitychange', () => this._beat(true));
    this.badge = document.createElement('div'); this.badge.id = 'coopBadge'; this.badge.hidden = true;
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    this._ui = () => { const ui = document.getElementById('ui'); if (ui && !this.badge.parentNode) ui.appendChild(this.badge); };
  }
  skip(name) { return this.guest && GUEST_SKIP.has(name); }
  _predict(f) { if (this.app.settings.coopPredict === false) return; try { f(); } catch (e) { console.warn('[coop pred]', e); } }
  // Laufzeit (Hin und zurück, geglättet); wackelt die Verbindung (> 300 ms oder Lücke), einmal melden
  _rtt(P, s0) {
    if (!P || !(s0 > 0)) return; const ms = performance.now() - s0; if (!(ms >= 0 && ms < 30000)) return;
    P.rtt = P.rtt != null ? P.rtt * .7 + ms * .3 : ms;
    const bad = P.rtt > LAGGY; if (bad && !P.laggy && this.guest && P.id === 0) this.app.ui?.toast(this.app.t('coop.t.laggy', { ms: Math.round(P.rtt) }), 'bad');
    if (bad !== !!P.laggy) { P.laggy = bad; this._badge(); }
  }
  // hb {away}: Lebenszeichen, solange keine Bilder laufen; away = Tab im Hintergrund (Host: die Halle steht still)
  _beat(force) {
    if (!this.active || !this.net) return;
    if ((this.pqN = (this.pqN || 0) + 1) % 2 === 0) { const m = { t: 'pq', s: +performance.now().toFixed(1) }; if (this.host) this._toAll(m); else this._send(0, m); }   // Laufzeit alle 2 s
    const away = document.hidden ? 1 : 0;
    if (!force && !away && performance.now() - (this.txAt || 0) < 900) return;   // Spielschleife läuft: „p“ reicht
    const m = { t: 'hb', away }; if (this.host) this._toAll(m); else this._send(0, m);
  }
  // Gast: Büro-PC und Server öffnen den eigenen Laptop (Anzeige lokal, Aktionen gehen an den Host)
  _guestUse(ia) {
    ia.aim(); const st = ia.tStation();
    if (st?.type === 'desk' || (st && this.app.automation?._mine?.(ia)?.type === 'server')) { this.app.ui?.openLaptop(); return true; }
    if (!ia.carry && this.app.logi?._boardAt(ia)) { this.app.logi.toCart(); return true; }   // Bau-Tafel: eigener Warenkorb (beim Host landete es in dessen Korb)
    return false;
  }
  saveFix(d) { if (this.host) this.sync.saveFix(d); }
  save() { return { players: this.known }; }
  load(d) { if (!this.guest) this.known = d?.players && typeof d.players === 'object' ? { ...d.players } : {}; }
  clear() { if (!this.guest) this.known = {}; }

  // ---------- Raum öffnen / beitreten / verlassen ----------
  async openRoom() {
    if (this.active || this.busy) return { ok: false };
    this.busy = true; this.err = ''; this.status = 'opening'; this._refresh();
    try {
      for (let k = 0; k < 4; k++) {
        const code = newCode(), net = this._net();
        try { await net.host(code); this.net = net; this.code = code; break; } catch (e) { if (e.message !== 'taken') throw e; }
      }
      if (!this.net) throw new Error('net');
      this.role = 'host'; this.myId = 0; this.status = 'open'; this._wire();
      this.app.events('coop', { host: true, code: this.code });
      return { ok: true, code: this.code };
    } catch (e) { this.err = e.message || 'net'; this.status = ''; return { ok: false, err: this.err }; }
    finally { this.busy = false; this._refresh(); }
  }
  async joinRoom(code, name, look) {
    code = cleanCode(code); if (this.active || this.busy) return { ok: false };
    if (code.length !== 5) { this.err = 'code'; this._refresh(); return { ok: false, err: 'code' }; }
    this.busy = true; this.err = ''; this.status = 'joining'; this._refresh();
    const net = this._net();
    try {
      await net.join(code);
      this.net = net; this.role = 'guest'; this.code = code; this._wire();
      const w = new Promise((res, rej) => { this._welcome = { res, rej }; setTimeout(() => rej(new Error('timeout')), 20000); });
      this._send(0, { t: 'hello', name: cleanName(name) || 'Player', look: look | 0, v: SAVE_VERSION, proto: PROTO });
      const m = await w;
      this._enter(m);
      return { ok: true };
    } catch (e) {
      this.err = e.message || 'net'; this.status = ''; this.role = null;
      try { net.close(); } catch (x) { /* egal */ } this.net = null;
      return { ok: false, err: this.err };
    } finally { this._welcome = null; this.busy = false; this._refresh(); }
  }
  // why: 'quiet' (Seite zu) · undefined (selbst verlassen) · 'hostLeft' · 'lost' · 'kicked'
  leave(why) {
    if (!this.active) return;
    const was = this.role;
    const copy = was === 'guest' && why !== 'quiet' ? this.sync.copySnapshot() : null;   // Koop-Kopie: Stand vor dem Abbau festhalten
    if (this.host) { this._toAll({ t: 'end' }); for (const P of this.players.values()) { this.app.defense?.park?.(P); this.sync.dropFor(P); } }
    else if (why !== 'lost' && why !== 'hostLeft') this._send(0, { t: 'bye' });
    if (was === 'guest') this.sync.unpatchGuest();
    const net = this.net; this.net = null; setTimeout(() => net?.close(), 60);
    for (const id of [...this.players.keys()]) this._removeAvatar(id);
    const code = this.code;
    this.role = null; this.code = ''; this.status = ''; this.parts.clear();
    if (why === 'quiet') return;
    const a = this.app;
    if (was === 'guest' && why === 'lost' && code) { a.coopLock = true; this._reconnect(code, copy); a.events('coop', { left: true, why }); return; }
    if (was === 'guest') {
      // Die Welt ist jetzt die Kopie des Hosts: nicht speichern, bis ein eigener Stand geladen ist (main.js: coopLock)
      a.coopLock = true;
      if (why) a.ui?.toast(a.t(why === 'hostLeft' ? 'coop.t.hostLeft' : why === 'kicked' ? 'coop.t.kicked' : 'coop.t.lost'), 'bad');
      a.ui?.showMenu();
      if (copy) this._offerCopy(copy);
    }
    a.events('coop', { left: true, why }); this._refresh();
  }
  // Gast: Verbindung weg → bis zu 3 neue Versuche (Titelmenü › Koop zeigt den Stand), erst danach Menü + Koop-Kopie wie bisher.
  // Der Host erkennt den gleichen Namen und gibt den gemerkten Platz zurück (hello: alte Verbindung wird ersetzt).
  async _reconnect(code, copy) {
    const a = this.app, ui = a.ui, WAIT = [1200, 3500, 7000];
    this.retry = { n: 0 }; this.lastCode = code;
    ui?.showMenu(); if (ui) { ui.page = 'coop'; ui.renderMenu(); }
    ui?.toast(a.t('coop.t.lost'), 'bad');
    for (let i = 0; i < WAIT.length; i++) {
      this.retry.n = i + 1; this._refresh();
      await new Promise(r => setTimeout(r, WAIT[i]));
      if (this.active || !this.retry || ui?.mode !== 'menu') { this.retry = null; this._refresh(); return; }   // inzwischen selbst beigetreten / Spiel geladen
      const r = await this.joinRoom(code, a.settings.coopName, a.settings.coopLook);
      if (r.ok) { this.retry = null; return; }
      if (r.err === 'full' || r.err === 'version') break;
    }
    this.retry = null; this._refresh();
    if (copy && ui?.mode === 'menu' && !this.active) this._offerCopy(copy);
  }
  // Gast: Koop-Kopie anbieten (eigener Platz „Koop-Kopie“, solo weiterspielbar; läuft danach getrennt vom Host weiter)
  async _offerCopy(d) {
    const a = this.app, t = a.t, ui = a.ui; if (!ui?.confirm) return false;
    const ok = await ui.confirm({ title: t('coop.copyT'), text: t(SAVE.read('coop') ? 'coop.copyQOver' : 'coop.copyQ'), ok: t('coop.copyOk'), cancel: t('coop.copyNo') });
    if (!ok) return false;
    const r = SAVE.write('coop', d, false);
    ui.toast(t(r ? 'coop.copySaved' : 'load.saveFail'), r ? 'good' : 'bad'); if (r && ui.page === 'load') ui.renderPage();
    return r;
  }
  // ---------- Aufträge verteilen (Leon 04.12.2026): c.who = Spielername, leer = alle. Jeder darf zuweisen (Gast: Anfrage an den Host, sofort sichtbar) ----------
  meName() { return this.guest ? this.myName : this.app.settings.coopName; }
  colorOf(name) { const p = this.list().find(x => x.name === name); return p ? LOOK_COL[p.look] || '#999' : '#7d838a'; }
  assign(cid, who) {
    const c = this.app.eco?.contract(+cid); if (!c) return { ok: false, err: 'x' };
    who = cleanName(who || '');
    if (who) c.who = who; else delete c.who;
    if (this.guest) this.sync.call('assign', [+cid, who]);
    else this.app.events('assign', { cid: c.id, who });
    return { ok: true };
  }
  nameOf(id) { if (id === 0 && this.host) return this.app.settings.coopName; if (id === this.myId && this.guest) return this.myName; return this.players.get(id)?.name || '?'; }
  _net() { return (this.app.coopNet || this.mode) === 'local' ? new LocalNet() : new PeerNet(); }
  _wire() {
    const n = this.net;
    n.onOpen = id => { this.players.set(id, { id, pending: true, seen: performance.now() }); };
    n.onText = (id, s) => this._recv(id, s);
    n.onClose = id => this._gone(id);
  }

  // ---------- Senden (mit Stücken für große Nachrichten) ----------
  _send(id, m, s = JSON.stringify(m)) {
    if (!this.net) return; this.txAt = performance.now();
    if (s.length <= CHUNK) return this.net.send(id, s);
    const mid = Math.random().toString(36).slice(2, 8), n = Math.ceil(s.length / CHUNK);
    for (let i = 0; i < n; i++) this.net.send(id, JSON.stringify({ t: '~', m: mid, i, n, s: s.slice(i * CHUNK, (i + 1) * CHUNK) }));
  }
  _toAll(m, except = -1) { let s; for (const [id, P] of this.players) if (id !== except && !P.pending && id !== 0) this._send(id, m, s ??= JSON.stringify(m)); }   // Text nur einmal bauen (Weltabgleich ~2 KB, 8×/s je Gast)
  _recv(id, s) {
    let m; try { m = JSON.parse(s); } catch (e) { return; }
    if (m.t === '~') {   // Stück: sammeln
      const k = id + ':' + m.m; let b = this.parts.get(k); if (!b) this.parts.set(k, b = []);
      b[m.i] = m.s; if (b.filter(x => x != null).length < m.n) return;
      this.parts.delete(k); try { m = JSON.parse(b.join('')); } catch (e) { return; }
    }
    const P = this.players.get(id); if (P) P.seen = performance.now();
    if (this.host) this._hostMsg(id, m); else this._guestMsg(m);
  }
  _gone(id) {
    if (this.guest && id === 0) { this.leave('lost'); return; }
    const P = this.players.get(id); if (!P) return;
    const name = P.name; if (this.host) { this.app.defense?.park?.(P); this.sync.dropFor(P); } this._removeAvatar(id);   // Waffe/Gürtel/Weste merkt sich defense (park)
    if (this.host && name) { this._toAll({ t: 'leave', id }); this.app.ui?.toast(this.app.t('coop.t.left', { name }), ''); this.app.save?.(); }
    this._refresh();
  }

  // ---------- Host ----------
  _hostMsg(id, m) {
    const a = this.app, P = this.players.get(id); if (!P) return;
    if (m.t === 'hello') {
      if (m.proto !== PROTO || m.v !== SAVE_VERSION) { this._send(id, { t: 'reject', why: 'version' }); setTimeout(() => this.net?.close(id), 300); this.players.delete(id); return; }
      if ([...this.players.values()].filter(x => !x.pending).length >= MAX_GUESTS) { this._send(id, { t: 'reject', why: 'full' }); setTimeout(() => this.net?.close(id), 300); this.players.delete(id); return; }
      // Wiedereinstieg nach Verbindungsabbruch: alte Verbindung mit gleichem Namen hängt noch → weg damit (gleicher Name, gemerkter Platz)
      const stale = [...this.players.values()].find(x => x !== P && !x.pending && x.name && x.name === (cleanName(m.name) || 'Player') && performance.now() - (x.seen || 0) > 2500);
      if (stale) { this.net?.close(stale.id); this._gone(stale.id); }
      let name = cleanName(m.name) || 'Player'; const taken = new Set([a.settings.coopName, ...[...this.players.values()].map(x => x.name)]);
      for (let k = 2; taken.has(name); k++) name = cleanName(m.name).slice(0, 13) + ' ' + k;
      const look = ((m.look | 0) % LOOKS + LOOKS) % LOOKS, spawn = this._spawnFor(name);
      Object.assign(P, { pending: false, name, look });
      this._addAvatar(id, name, look, spawn.p, spawn.yaw);
      a.defense?.unpark?.(id, name);   // Wiedereinstieg: gemerkte Waffe, Gürtel und Weste zurück
      const me = this._myPose(), players = [{ id: 0, name: a.settings.coopName, look: a.settings.coopLook, p: me.p, y: me.y }];
      for (const [i, x] of this.players) if (i !== id && !x.pending && x.w) players.push({ id: i, name: x.name, look: x.look, p: x.w.pos.toArray(), y: x.tgt.y });
      a.save?.();   // frischer Stand
      this._send(id, { t: 'welcome', id, name, code: this.code, snap: a.snapshot(), spawn: { p: spawn.p.toArray(), yaw: spawn.yaw }, players });
      this.sync.resetSent();   // nächster Abgleich schickt alles (Hände, getragene Kisten, Stationen)
      this._toAll({ t: 'join', id, name, look, p: spawn.p.toArray(), y: spawn.yaw }, id);
      a.ui?.toast(a.t('coop.t.joined', { name }), 'good'); a.audio?.play('ui_ok'); a.events('coop', { joined: name });
      this._refresh();
    } else if (m.t === 'p' && !P.pending) {
      this._pose(id, m); this._toAll({ ...m, i: id }, id);
      this.known[P.name] = { p: m.p.map(v => +(+v).toFixed(2)), yaw: +(+m.y).toFixed(3) };
    } else if (m.t === 'a' && !P.pending) this.sync.act(P, m);
    else if (m.t === 'rpc' && !P.pending) this.sync.rpc(P, m);
    else if (m.t === 'bye') { this.net?.close(id); this._gone(id); }
    else if (m.t === 'hb') { if (!!m.away !== !!P.away) { P.away = !!m.away; this._badge(); } }
    else if (m.t === 'pq') this._send(id, { t: 'pr', s: m.s });
    else if (m.t === 'pr') this._rtt(P, m.s);
    else if (m.t === 'mk' && !P.pending) { const mk = { ...m, i: id }; this._toAll(mk, id); a.events('coopMark', mk); }
  }
  // Startplatz: gemerkter Platz (wenn frei), sonst neben dem Host
  _spawnFor(name) {
    const a = this.app, k = this.known[name];
    if (k?.p && this._free(new THREE.Vector3().fromArray(k.p))) return { p: new THREE.Vector3().fromArray(k.p), yaw: k.yaw || 0 };
    const me = a.player.pos, yaw = a.player.yaw;
    for (let i = 0; i < 16; i++) {
      const ang = yaw + Math.PI / 2 + (i % 8) * Math.PI / 4, r = i < 8 ? 1.4 : 2.4;
      const p = new THREE.Vector3(me.x + Math.sin(ang) * r, me.y, me.z + Math.cos(ang) * r);
      if (this._free(p) && !this._taken(p)) return { p, yaw };
    }
    return { p: me.clone().add(new THREE.Vector3(.9, 0, 0)), yaw };
  }
  _free(p) {
    const ph = this.app.phys;
    return !ph.overlaps([{ c: [0, .95, 0], h: [.24, .8, .24], q: [0, 0, 0, 1] }], p, new THREE.Quaternion(), ((0xffff) << 16) | (G.STATIC | G.CASE | G.TRUCK));
  }
  _taken(p) { for (const P of this.players.values()) if (P.w && P.w.pos.distanceTo(p) < .9) return true; return false; }

  // ---------- Gast ----------
  _guestMsg(m) {
    const a = this.app;
    if (m.t === 'welcome') { this._welcome?.res(m); return; }
    if (m.t === 'reject') { this._welcome?.rej(new Error(m.why || 'net')); return; }
    if (m.t === 'join') { this._addAvatar(m.id, m.name, m.look, new THREE.Vector3().fromArray(m.p), m.y); a.ui?.toast(a.t('coop.t.joined', { name: m.name }), 'good'); this._refresh(); }
    else if (m.t === 'leave') { const n = this.players.get(m.id)?.name; this._removeAvatar(m.id); if (n) a.ui?.toast(a.t('coop.t.left', { name: n }), ''); this._refresh(); }
    else if (m.t === 'p') this._pose(m.i, m);
    else if (m.t === 'w') this.sync.apply(m);
    else if (m.t === 'rpcR') this.sync.rpcReply(m);
    else if (m.t === 'toast') a.ui?.toast(m.text, m.kind || '');
    else if (m.t === 'tk') { a.ui?.toast(a.t(m.k, m.v || {}), m.kind || ''); if (m.s) a.audio?.play(m.s); }
    else if (m.t === 'ft') a.firstTime?.(String(m.id), m.v || undefined);   // Erstmals-Hinweis zur eigenen Aktion (firsttime.js)
    else if (m.t === 'sfx') { if (!this.sync.muted(m.name)) a.audio?.play(m.name, m.vol != null ? { vol: m.vol } : undefined); }
    else if (m.t === 'lt') { if (m.tab && a.ui) a.ui.tab = m.tab; a.ui?.openLaptop(); }
    else if (m.t === 'hb') { const H = this.players.get(0); if (H && !!m.away !== !!H.away) { H.away = !!m.away; a.ui?.toast(a.t(H.away ? 'coop.t.hostAway' : 'coop.t.hostBack'), H.away ? 'info' : 'good'); this._badge(); } }
    else if (m.t === 's') { const S = a.eco?.S; if (S) { S.time = m.time; S.money = m.money; S.xp = m.xp; } for (const [id, ms] of Object.entries(m.r || {})) { const P = this.players.get(+id); if (P && +id !== this.myId) P.rtt = ms; } }
    else if (m.t === 'pq') this._send(0, { t: 'pr', s: m.s });
    else if (m.t === 'pr') this._rtt(this.players.get(0), m.s);
    else if (m.t === 'mk') a.events('coopMark', m);
    else if (m.t === 'tp') { a.player.spawn(new THREE.Vector3().fromArray(m.p), +m.y || a.player.yaw); }
    else if (m.t === 'world') { const me = this._myPose(); this.sync.resetGuest(); a.applySnapshot(m.snap); this.sync.patchEco(); this.sync.hideLocal(); this.sync.kinAll(); a.player.spawn(new THREE.Vector3().fromArray(me.p), me.y); a.ui?.toast(a.t('coop.t.world'), 'info'); }
    else if (m.t === 'end') this.leave(m.kick ? 'kicked' : 'hostLeft');
    else if (m.t === 'dx') a.events('coopDefense', m);   // Verteidigung (defense.js): Einbrecher, Treffer, Lebenspunkte, Blut – Spiegel vom Host
  }
  _enter(m) {
    const a = this.app;
    a.coopLock = true; this.myId = m.id; this.myName = m.name;
    this.sync.resetGuest(); a.applySnapshot(m.snap);
    a.interact.hand = []; a.interact._view();   // Hände kommen gleich vom Host (im Spielstand stecken die Hände des Hosts)
    this.sync.patchGuest(); this.sync.patchEco(); this.sync.hideLocal(); this.sync.kinAll();
    a.player.spawn(new THREE.Vector3().fromArray(m.spawn.p), m.spawn.yaw);
    this.players.set(0, { id: 0, seen: performance.now() });   // Verbindung zum Host (Lebenszeichen)
    for (const x of m.players) this._addAvatar(x.id, x.name, x.look, new THREE.Vector3().fromArray(x.p), x.y);
    this.status = 'in';
    a.ui?.play(); a.ui?.toast(a.t('coop.t.welcome', { code: this.code }), 'good'); a.audio?.play('ui_ok');
    a.events('coop', { guest: true, code: this.code });
  }

  // ---------- Figuren der anderen ----------
  _addAvatar(id, name, look, p, yaw) {
    const a = this.app; let P = this.players.get(id);
    if (!P) this.players.set(id, P = { id, seen: performance.now() });
    if (P.w) this._dropAvatar(P);
    const w = makePerson(a, 'cust_' + (((look | 0) % LOOKS + LOOKS) % LOOKS));
    w.pos.copy(p); placePerson(a, w, p, yaw + Math.PI); w.obj.position.y = p.y; w.isMate = true;
    w.obj.traverse(o => { o.userData.coop = id; });
    const tag = nameTag(name, LOOK_COL[look] || '#ccc'); tag.position.y = 2.12; w.obj.add(tag);
    const ph = a.phys, R = ph.R;
    const body = ph.world.createRigidBody(R.RigidBodyDesc.kinematicPositionBased().setTranslation(p.x, p.y + .9, p.z));
    const col = ph.world.createCollider(R.ColliderDesc.capsule(.55, .28).setCollisionGroups(GROUPS.mate), body);
    col.setEnabled(false);   // erst einschalten, wenn man nicht mehr ineinander steht
    Object.assign(P, { name, look, w, tag, body, col, tgt: { p: p.clone(), y: yaw, a: 0 } });
    return P;
  }
  _dropAvatar(P) {
    if (!P?.w) return;
    removePerson(P.w); P.tag?.material.map.dispose(); P.tag?.material.dispose();
    if (P.body) this.app.phys.world.removeRigidBody(P.body);
    P.w = P.tag = P.body = P.col = null;
  }
  _removeAvatar(id) { this._dropAvatar(this.players.get(id)); this.players.delete(id); }
  _pose(id, m) {
    const P = this.players.get(id); if (!P?.tgt || !Array.isArray(m.p)) return;
    P.tgt.p.set(+m.p[0] || 0, +m.p[1] || 0, +m.p[2] || 0); P.tgt.y = +m.y || 0; P.tgt.a = +m.a || 0;
    if (this.host) P.keys = fromBits(m.k | 0);
  }
  _myPose() { const pl = this.app.player; return { p: pl.pos.toArray().map(v => +v.toFixed(3)), y: +pl.yaw.toFixed(3), a: +pl.pitch.toFixed(2) }; }

  // ---------- pro Bild (auch in Pause/Menü: Verbindung bleibt lebendig) ----------
  frame(dt) {
    this._ui();
    if (!this.active) return;
    const a = this.app, now = performance.now();
    // eigene Lage senden: in Bewegung oft, sonst als Lebenszeichen
    const kb = this.guest && (a.vehicles?.drive || a.cars?.mine?.()) && a.player.enabled ? keyBits(a.player.keys) : 0;   // Gast fährt (Stapler/Luxusauto): Tasten gehen mit
    const me = this._myPose(), moved = !this.last || Math.hypot(me.p[0] - this.last.p[0], me.p[1] - this.last.p[1], me.p[2] - this.last.p[2]) > .004 || Math.abs(me.y - this.last.y) > .004 || Math.abs(me.a - this.last.a) > .01;
    this.sendT += dt;
    if (this.sendT >= (moved ? SEND_MOVE : SEND_IDLE) || kb !== (this.lastK || 0)) {
      this.sendT = 0; this.last = me; this.lastK = kb; const m = { t: 'p', i: this.myId, ...me, ...(this.guest ? { k: kb } : {}) };
      if (this.host) this._toAll(m); else this._send(0, m);
    }
    if (this.host) {
      if ([...this.players.values()].some(P => P.name)) { this.sync.hostTick(dt); this.sync.pourStep(dt); }
      this.syncT += dt;
      if (this.syncT > 1) { this.syncT = 0; const S = a.eco?.S, r = {}; for (const P of this.players.values()) if (P.name && P.rtt != null) r[P.id] = Math.max(1, Math.round(P.rtt)); if (S) this._toAll({ t: 's', time: S.time, money: S.money, xp: S.xp, r }); }
    }
    if (this.guest) this.sync.guestFrame(dt);
    // Zeitüberschreitung
    // eigenes Standbild (Tab im Hintergrund, Shader übersetzen): Nachrichten der anderen liegen noch ungelesen in der Schlange → nicht als Abriss werten
    if (now - (this.lastFrameAt || now) > 2000) for (const P of this.players.values()) P.seen = now;
    this.lastFrameAt = now;
    for (const [id, P] of [...this.players]) if (now - (P.seen || now) > TIMEOUT * 1000) { if (this.guest && id === 0) { this.leave('lost'); return; } this.net?.close(id); this._gone(id); }
    // Figuren nachführen
    const k = 1 - Math.exp(-dt * 12), mePos = a.player.pos;
    for (const P of this.players.values()) {
      const w = P.w; if (!w) continue;
      const tp = P.tgt.p, ox = w.pos.x, oz = w.pos.z, seat = this._seat(P.id);
      if (seat) { w.pos.copy(seat.p); w.heading = seat.h; w.sit = { k: 1, seat: seat.y }; if (P.col?.isEnabled()) P.col.setEnabled(false); }   // fährt Stapler: sitzt im Fahrersitz
      else { if (w.sit) w.sit = null; if (w.pos.distanceTo(tp) > 4) w.pos.copy(tp); else w.pos.lerp(tp, k); }
      const moved2 = seat ? 0 : Math.hypot(w.pos.x - ox, w.pos.z - oz), dh = seat ? 0 : wrap(P.tgt.y + Math.PI - w.heading);
      w.heading = wrap(w.heading + dh * k); w.dist += moved2 + Math.abs(dh * k) * .15; w.speedNow = dt > 0 ? moved2 / dt : 0; w.turning = Math.abs(dh) > .25;
      w.obj.position.copy(w.pos); w.obj.rotation.y = w.heading;
      a.staff?._animate(w, Math.max(dt, 1e-4));
      const head = w.parts.head; if (head) head.rotateX(-Math.max(-.7, Math.min(.7, P.tgt.a)) * .7);
      P.body?.setNextKinematicTranslation({ x: w.pos.x, y: w.pos.y + .9, z: w.pos.z });
      if (P.col && !P.col.isEnabled() && Math.hypot(w.pos.x - mePos.x, w.pos.z - mePos.z) > .75) P.col.setEnabled(true);
    }
    if (dt > 0 && (this.badgeT = (this.badgeT || 0) + dt) > .5) { this.badgeT = 0; this._badge(); }
  }
  // Fahrersitz des Staplers bzw. Luxusautos, den Spieler id gerade fährt (Figur sitzt dort): {p, h, y}
  _seat(id) {
    const car = this.app.cars?.seat?.(id); if (car) return car;   // Luxusauto (cars.js)
    const V = Object.values(this.app.vehicles?.V || {}).find(V => V.by === id && V.mode === 'drive'); if (!V) return null;
    const m = V.M.marks.m_seat?.p || new THREE.Vector3(0, 1, .3); V.obj.updateMatrixWorld(true);
    const p = m.clone().applyMatrix4(V.obj.matrixWorld); return { p: p.setY(V.pos.y), h: V.yaw + Math.PI, y: Math.max(.3, m.y) };
  }
  list() {
    const a = this.app, out = [];
    if (this.host) out.push({ id: 0, name: a.settings.coopName, look: a.settings.coopLook, me: true, host: true });
    for (const P of this.players.values()) if (P.name || (P.id === 0 && this.guest)) out.push({ id: P.id, name: P.name || '?', look: P.look, host: P.id === 0, away: !!P.away, ms: P.rtt != null ? Math.max(1, Math.round(P.rtt)) : 0, lag: !!P.laggy || (performance.now() - (P.seen || 0) > 3000) });
    if (this.guest) out.push({ id: this.myId, name: this.myName, look: a.settings.coopLook, me: true });
    return out.sort((x, y) => (y.host - x.host) || x.id - y.id);
  }
  kick(id) { if (!this.host) return; this._send(id, { t: 'end', kick: true }); setTimeout(() => { this.net?.close(id); this._gone(id); }, 200); }

  // ---------- Oberfläche: Menüseite „Koop“ (ui.js renderPage/act) und Anzeige im Spiel ----------
  _refresh() { const u = this.app.ui; if (u && u.page === 'coop' && (u.mode === 'menu' || u.mode === 'pause')) u.renderPage(); this._badge(); }
  _badge() {
    const b = this.badge; if (!b) return;
    const on = this.active && this.app.ui?.mode !== 'menu'; b.hidden = !on; if (!on) return;
    const tl = document.querySelector('.hud-tl')?.getBoundingClientRect(), top = tl && tl.height ? Math.round(tl.bottom + 8) + 'px' : '';   // unter Konto/Uhr/Kosten (Höhe wechselt)
    if (b.style.top !== top) b.style.top = top;
    const html = `<b>${esc(this.app.t('coop.badge'))} · ${esc(this.code)}</b>` + this.list().map(p => `<span><i style="background:${LOOK_COL[p.look] || '#999'}"></i>${esc(p.name)}${p.me ? ` <small class="me">(${esc(this.app.t('coop.you'))})</small>` : ''}${p.away ? ` <em>${esc(this.app.t('coop.away'))}</em>` : ''}${p.ms ? ` <small class="${p.lag ? 'lag' : ''}">${p.ms} ms</small>` : ''}</span>`).join('');
    if (html !== this.badgeHtml) { this.badgeHtml = html; b.innerHTML = html; }
  }
  page() {
    const a = this.app, t = a.t, s = a.settings, pause = a.ui.mode === 'pause';
    const looks = `<div class="co-looks">${LOOK_COL.map((c, i) => `<button class="co-look${s.coopLook === i ? ' on' : ''}" data-act="coop" data-do="look" data-v="${i}" style="--c:${c}" title="${i + 1}"></button>`).join('')}</div>`;
    const me = `<div class="co-me"><label><span>${esc(t('coop.name'))}</span><input id="coName" maxlength="16" value="${esc(s.coopName)}" ${this.active ? 'disabled' : ''}></label><div><span>${esc(t('coop.look'))}</span>${looks}</div></div>`;
    const ek = 'coop.err.' + this.err, err = this.err ? `<p class="co-err">${esc(t(ek) === ek ? t('coop.err.net') : t(ek))}</p>` : '';
    const list = () => `<ul class="co-list">${this.list().map(p => `<li><i style="background:${LOOK_COL[p.look] || '#999'}"></i><b>${esc(p.name)}</b>${p.host ? `<em>${esc(t('coop.hostTag'))}</em>` : ''}${p.me ? `<em>${esc(t('coop.you'))}</em>` : ''}${this.host && !p.me ? `<button class="iconbtn red" data-act="coop" data-do="kick" data-id="${p.id}" title="${esc(t('coop.kick'))}">${X}</button>` : ''}</li>`).join('')}</ul>`;
    const netNote = `<p class="pg-note">${esc(t(this.mode === 'local' ? 'coop.noteLocal' : 'coop.notePeer'))}</p>`;
    if (this.host) return `<p class="pg-note">${esc(t('coop.openNote'))}</p>
      <div class="co-code"><small>${esc(t('coop.code'))}</small><b>${esc(this.code)}</b><button class="btn ghost sm" data-act="coop" data-do="copy">${esc(t('coop.copy'))}</button></div>
      <h4 class="co-h">${esc(t('coop.players', { n: this.list().length, max: MAX_GUESTS + 1 }))}</h4>${list()}
      <p class="pg-note">${esc(t('coop.saveNote'))}</p>
      <div class="pg-foot"><button class="btn red" data-act="coop" data-do="close">${esc(t('coop.close'))}</button></div>`;
    if (this.guest) return `<p class="pg-note">${esc(t('coop.inNote', { code: this.code }))}</p>
      <h4 class="co-h">${esc(t('coop.players', { n: this.list().length, max: MAX_GUESTS + 1 }))}</h4>${list()}
      <p class="pg-note">${esc(t('coop.guestNote'))}</p>
      <div class="pg-foot"><button class="btn red" data-act="coop" data-do="leave">${esc(t('coop.leave'))}</button></div>`;
    const busy = this.retry ? `<p class="co-busy">${esc(t('coop.st.retry', { n: this.retry.n, max: 3 }))}</p>` : this.busy ? `<p class="co-busy">${esc(t('coop.st.' + this.status))}</p>` : '';
    if (pause) return `${me}<div class="co-box"><h4 class="co-h">${esc(t('coop.hostH'))}</h4><p class="pg-note">${esc(t('coop.hostText'))}</p>${netNote}
      <button class="btn hz" data-act="coop" data-do="open" ${this.busy ? 'disabled' : ''}>${esc(t('coop.open'))}</button>${busy}${err}</div>`;
    return `${me}<div class="co-box"><h4 class="co-h">${esc(t('coop.joinH'))}</h4><p class="pg-note">${esc(t('coop.joinText'))}</p>
      <div class="co-join"><input id="coCode" maxlength="6" placeholder="ABCDE" autocomplete="off" spellcheck="false" value="${esc(this.lastCode || '')}"><button class="btn hz" data-act="coop" data-do="join" ${this.busy ? 'disabled' : ''}>${esc(t('coop.join'))}</button></div>${busy}${err}${netNote}</div>
      <div class="co-box"><h4 class="co-h">${esc(t('coop.hostH'))}</h4><p class="pg-note">${esc(t('coop.hostHint'))}</p></div>`;
  }
  async act(ds) {
    const a = this.app, s = a.settings, nameEl = document.getElementById('coName');
    if (nameEl && !this.active) { const n = cleanName(nameEl.value); if (n) s.coopName = n; }
    const keep = () => a.applySettings();
    switch (ds.do) {
      case 'look': s.coopLook = +ds.v; keep(); this._refresh(); break;
      case 'open': { keep(); const r = await this.openRoom(); if (r.ok) a.audio?.play('ui_ok'); break; }
      case 'join': {
        keep(); const code = document.getElementById('coCode')?.value || ''; this.lastCode = cleanCode(code);
        await this.joinRoom(code, s.coopName, s.coopLook); break;
      }
      case 'copy': try { await navigator.clipboard.writeText(this.code); a.ui.toast(a.t('coop.copied'), 'good'); } catch (e) { a.ui.toast(this.code, 'info'); } break;
      case 'kick': this.kick(+ds.id); break;
      case 'close': if (await a.ui.confirm({ title: a.t('coop.close'), text: a.t('coop.closeQ'), ok: a.t('coop.close'), danger: true })) { this.leave(); this._refresh(); } break;
      case 'leave': if (await a.ui.confirm({ title: a.t('coop.leave'), text: a.t('coop.leaveQ'), ok: a.t('coop.leave'), danger: true })) this.leave(); break;
    }
  }
}
const X = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

// Namensschild über dem Kopf (durch Wände sichtbar: man findet sich in der Halle)
function nameTag(name, col) {
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 112; const g = cv.getContext('2d');
  g.font = '700 58px "Barlow Condensed", "Arial Narrow", sans-serif'; const w = Math.min(470, g.measureText(name).width + 96);
  g.fillStyle = 'rgba(18,20,22,.82)'; g.beginPath(); g.roundRect(256 - w / 2, 14, w, 84, 16); g.fill();
  g.fillStyle = col; g.beginPath(); g.arc(256 - w / 2 + 40, 56, 15, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#f1ead6'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(name, 256 - w / 2 + 68, 58, w - 84);
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, toneMapped: false }));
  s.scale.set(.82, .18, 1); s.renderOrder = 6; return s;
}

const CSS = `
#coopBadge { position: fixed; left: 20px; top: 176px; z-index: 5; display: flex; flex-direction: column; gap: 3px; padding: 8px 12px 9px; background: rgba(18,20,22,.72); border-left: 3px solid var(--hz); pointer-events: none;
  font: 600 14px var(--cond); letter-spacing: .03em; color: var(--text); }
#coopBadge small { font: 600 12px var(--cond); color: #8fd68a; } #coopBadge small.lag { color: #ff6f63; } #coopBadge small.me { color: #a9a596; } #coopBadge em { font-style: normal; color: #e7b21e; font-size: 12px; }
#coopBadge b { font: 700 12px var(--cond); color: var(--hz); text-transform: uppercase; letter-spacing: .12em; }
#coopBadge span { display: flex; align-items: center; gap: 7px; } #coopBadge i, .co-list i { width: 10px; height: 10px; border-radius: 50%; flex: none; }
#ui[data-mode=laptop] #coopBadge { display: none; }
.co-me { display: grid; grid-template-columns: 1fr auto; gap: 18px; align-items: end; padding: 12px 14px; background: var(--panel2); border: 1px solid var(--line); margin-bottom: 14px; }
.co-me label, .co-me > div { display: grid; gap: 6px; } .co-me span { font: 700 12px var(--cond); text-transform: uppercase; letter-spacing: .1em; color: var(--muted); }
.co-me input, .co-join input { padding: 8px 12px; background: #0d1215; border: 1px solid #2e3a42; color: var(--text); font: 600 17px 'Barlow'; outline: none; }
.co-me input:focus, .co-join input:focus { border-color: var(--hz); } .co-me input:disabled { opacity: .6; }
.co-looks { display: flex; gap: 6px; } .co-look { width: 30px; height: 30px; border-radius: 50%; border: 2px solid transparent; background: var(--c); cursor: pointer; box-shadow: inset 0 -3px 0 rgba(0,0,0,.25); }
.co-look.on { border-color: var(--hz); box-shadow: 0 0 0 2px #17181a inset; } .co-look:hover { transform: translateY(-1px); }
.co-box { padding: 14px; border: 1px solid var(--line); margin-bottom: 14px; }
.co-h { margin: 0 0 8px; font: 700 15px var(--cond); text-transform: uppercase; letter-spacing: .1em; color: var(--tan); }
.co-join { display: flex; gap: 8px; margin: 4px 0 10px; } .co-join input { width: 170px; font: 26px var(--stencil); letter-spacing: .2em; text-transform: uppercase; text-align: center; }
.co-code { display: flex; align-items: center; gap: 18px; padding: 14px 18px; margin: 6px 0 16px; background: var(--paper); color: #1b1c1a; box-shadow: inset 0 -4px 0 var(--paper-d); }
.co-code small { font: 700 13px var(--cond); text-transform: uppercase; letter-spacing: .12em; } .co-code b { font: 46px/1 var(--stencil); letter-spacing: .18em; flex: 1; }
.co-code .btn.ghost { color: #1b1c1a; border-color: #8f8668; }
.co-list { list-style: none; margin: 0 0 14px; padding: 0; display: grid; gap: 6px; }
.co-list li { display: flex; align-items: center; gap: 10px; padding: 8px 12px; background: var(--panel2); border: 1px solid var(--line); }
.co-list b { font: 700 17px var(--cond); letter-spacing: .03em; } .co-list em { font: 700 11px var(--cond); font-style: normal; text-transform: uppercase; letter-spacing: .1em; padding: 1px 6px; background: #2a3036; color: #e7d9b0; }
.co-list .iconbtn { margin-left: auto; width: 28px; height: 28px; }
.co-err { color: var(--red); font-weight: 600; margin: 8px 0 0; } .co-busy { color: var(--hz); margin: 8px 0 0; font: 600 15px var(--cond); letter-spacing: .05em; }
`;
