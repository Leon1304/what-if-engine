// Ein laufendes Tal: allein, als Host (rechnet für alle) oder als Gast (zeigt den Stand des Hosts).
// Jeder Spieler behält laufend eine Kopie. Geht der Host, übernimmt ein Gast unter demselben Code; beim Wiedersehen gilt der Stand mit der höheren Revision (rev).
// Protokoll  Gast→Host: hello {proto, id, me, rev} · a {a} · give {s} · bye     Host→Gast: welcome {s, report?} · s {s} · fx {f} · want · reject {why} · end {next}
import * as X from './sim.js';
import { PeerNet, LocalNet, Wire, newCode } from './net.js';
// Tests mit mehreren Tabs (?net=local&me=x) bekommen je Tab einen eigenen Speicher
const q = new URLSearchParams(globalThis.location?.search || ''), PRE = 'eonvale.' + (q.get('net') === 'local' && q.get('me') ? `~${q.get('me')}.` : '');
const PROTO = 1, KEY = PRE + 'v.', SNAP = .5, DEAD = 12000;
const wait = ms => new Promise(r => setTimeout(r, ms));
export const store = {
  get(k, d = null) { try { const s = localStorage.getItem(PRE + k); return s == null ? d : JSON.parse(s); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(PRE + k, JSON.stringify(v)); return true; } catch { return false; } },
  del(k) { try { localStorage.removeItem(PRE + k); } catch { /* egal */ } },
  valleys() { const o = []; try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k.startsWith(KEY) && /\.v\.[A-Z0-9]{5}$/.test(k)) { const s = X.load(this.get(k.slice(PRE.length))); if (s) o.push(s); } } } catch { /* kein Speicher */ } return o.sort((a, b) => b.last - a.last); },
};
export const makeId = () => Array.from(crypto.getRandomValues(new Uint8Array(12)), b => (b % 36).toString(36)).join('');

export class Session {
  // ev: { state(S), fx(f), status(id, vars), report(r), closed(why) }
  constructor(me, ev, local = false) { this.me = me; this.ev = ev; this.local = local; this.role = null; this.S = null; this.guests = new Map(); this.stop = false; this.saveT = 0; this.snapT = 0; this.hits = new Map(); }
  _net() { return this.local ? new LocalNet() : new PeerNet(); }
  get open() { return this.role === 'host' && !!this.net; }
  get connected() { return this.role === 'guest' ? !!this.net : !!this.S; }

  // ---------- allein oder als Host ----------
  found() { this._own(X.create(newCode())); return this.S.code; }
  resume(S) { this._own(S); if (store.get('open.' + S.code)) this.openRoom(); }
  _own(S, quiet) {
    this.role = 'host'; this.S = S; for (const p of Object.values(S.players)) p.on = false;
    const seen = S.players[this.me.id]?.seen || 0, r = quiet ? null : X.offline(S); if (quiet) S.last = Date.now();
    S.last = Date.now(); X.join(S, this.me.id, this.me); clearInterval(this.timer); this.timer = setInterval(() => this._tick(), 250);
    if (r) this.ev.report({ ...r, news: this._news(S, seen) }); this._save(); this.ev.state(S);
  }
  _news(S, seen) { return seen ? S.log.filter(l => l.at > seen && ['build', 'tech', 'monument', 'leap', 'evWin', 'newValley'].includes(l.k)).slice(-6) : []; }
  async openRoom() {
    if (this.role !== 'host' || this.net || this.opening) return this.open; this.opening = true; this.ev.status('net.opening');
    try {
      const net = this._net(); await net.host(this.S.code); if (this.stop) { net.close(); return false; }
      this.net = net; this.wire = new Wire(net, (id, m) => this._fromGuest(id, m)); net.onTaken = () => this._rehost(); net.onOpen = id => this.guests.set(id, { seen: performance.now() }); net.onClose = id => this._gone(id);
      store.set('open.' + this.S.code, 1); this.ev.status('net.open'); return true;
    } catch (e) { this.ev.status(e.message === 'taken' ? 'net.joining' : 'net.fail'); if (e.message === 'taken') this._meet(); return false; } finally { this.opening = false; }
  }
  // Nach langem Schlaf (Handy gesperrt, Laptop zu) führt vielleicht längst ein Gast das Tal: Raum neu anmelden, bei „vergeben“ geht es als Gast weiter
  _rehost() { if (this.role !== 'host' || !this.net) return; const net = this.net; this.net = null; this.guests.clear(); net.close(); setTimeout(() => !this.stop && this.role === 'host' && this.openRoom(), 400); }
  // Der Code ist schon vergeben: jemand anders führt das Tal gerade → als Gast dazu, der neuere Stand gewinnt
  _meet() { clearInterval(this.timer); this._save(); const c = this.S; this.role = null; this.join(c.code, c); }
  _tick() {
    const now = performance.now(), S = this.S, dt = Math.max(0, (Date.now() - S.last) / 1000);
    if (dt > 180) { const r = X.offline(S); if (r) this.ev.report(r); } else { S.last = Date.now(); X.tick(S, dt); } if (dt > 90 && this.net) this._rehost();       // Gerät schlief
    for (const [id, g] of this.guests) if (now - g.seen > DEAD) { this.net?.close(id); this._gone(id); }
    if ((this.snapT += dt) >= SNAP) { this.snapT = 0; this._broadcast(); } if ((this.saveT += dt) >= 5) this._save(); this.ev.state(S);
  }
  _view() { const S = this.S, P = {}; for (const [i, p] of Object.entries(S.players)) { const { tok, tokT, ...r } = p; P[i] = r; } return { ...S, players: P, host: this.me.id }; }
  _broadcast() { if (!this.guests.size) return; const v = this._view(); for (const [id, g] of this.guests) if (g.pid) this.wire.send(id, { t: 's', s: v }); }
  _save() { this.saveT = 0; if (this.S) store.set('v.' + this.S.code, this.role === 'host' ? this._view() : this.S); }
  _fx(f) { if (!f) return; this.ev.fx(f); for (const [id, g] of this.guests) if (g.pid && g.pid !== f.pid) this.wire.send(id, { t: 'fx', f }); }
  _gone(id) { const g = this.guests.get(id); this.guests.delete(id); if (g?.pid && ![...this.guests.values()].some(x => x.pid === g.pid)) { X.part(this.S, g.pid); this._broadcast(); } }
  _fromGuest(id, m) {
    const g = this.guests.get(id); if (!g) return; g.seen = performance.now();
    const kick = why => { this.wire.send(id, { t: 'reject', why }); setTimeout(() => this.net?.close(id), 300); this.guests.delete(id); };
    if (m.t === 'hello') {
      if (m.proto !== PROTO) return kick('version'); const pid = m.id; if (!X.okId(pid)) return kick('version'); if (pid === this.me.id || [...this.guests].some(([i, x]) => i !== id && x.pid === pid && performance.now() - x.seen < 4000)) return kick('same');
      for (const [i, x] of this.guests) if (i !== id && x.pid === pid) { this.net.close(i); this.guests.delete(i); }        // alte, hängende Verbindung desselben Spielers
      if (X.online(this.S).length >= X.MAX_PLAYERS && !this.S.players[pid]?.on) return kick('full');
      const seen = this.S.players[pid]?.seen || 0; if (!X.join(this.S, pid, m.me || {})) return kick('version'); g.pid = pid;
      this.wire.send(id, { t: 'welcome', s: this._view(), news: this._news(this.S, seen) }); if (+m.rev > this.S.rev) this.wire.send(id, { t: 'want' }); this._broadcast();
    } else if (!g.pid) return;
    else if (m.t === 'a') { const r = X.act(this.S, g.pid, m.a); if (r.ok) { this._fx(r.fx); if (m.a.t !== 'hit') this._broadcast(); } }
    else if (m.t === 'give') this._adopt(m.s, g.pid);
    else if (m.t === 'bye') { this.net.close(id); this._gone(id); }
  }
  _adopt(raw, pid) {
    const N = X.load(raw), S = this.S; if (!N || N.code !== S.code || N.rev <= S.rev) return;
    store.set('v.' + S.code + '.bak', this._view()); const on = Object.entries(S.players).filter(([, p]) => p.on); for (const p of Object.values(N.players)) p.on = false;
    N.last = Date.now(); this.S = N; for (const [i, p] of on) X.join(N, i, p); this._save(); this._broadcast(); this.ev.state(N); this.ev.status('net.newer', { who: N.players[pid]?.name || '' });
  }

  // ---------- Gast ----------
  async join(code, copy = X.load(store.get('v.' + code))) {
    this.copy = copy; let n = 0;
    while (!this.stop) {
      this.ev.status(n ? 'net.lost' : 'net.joining', { code });
      const why = await this._try(code); if (!why) return true; if (this.stop) return false;
      if (why === 'same') { this.me.own ||= this.me.id; this.me.id = makeId(); continue; }      // zweiter Tab im selben Browser: eigene Figur
      if (why === 'full' || why === 'version') { this.ev.closed(why); return false; }
      // Niemand da: wer eine Kopie hat, führt das Tal selbst weiter; sonst warten, bis ein Freund es öffnet
      if (why === 'notfound' && this.copy) { const S = this.copy; this.copy = null; this._own(S, !!this.handover); const o = await this.openRoom(); if (o && this.handover) this.ev.status('net.youHost'); this.handover = false; return true; }
      n++; this.ev.status(why === 'notfound' ? 'net.sleeping' : 'net.fail', { code }); await wait(Math.min(8000, 2500 + n * 700));
    }
    return false;
  }
  async _try(code) {
    const net = this._net();
    try { await net.join(code); } catch (e) { return e.message; }
    if (this.stop) { net.close(); return 'stop'; }
    return new Promise(res => {
      let done = false; const end = why => { if (!done) { done = true; clearTimeout(to); if (why) net.close(); res(why); } }, to = setTimeout(() => end('timeout'), 12000);
      const wire = new Wire(net, (_, m) => {
        this.heard = performance.now();
        if (m.t === 'reject') end(String(m.why));
        else if (m.t === 'welcome') { this.role = 'guest'; this.net = net; this.wire = wire; this._mirror(m.s); if (m.news?.length) this.ev.report({ gain: {}, gone: 0, pop: 0, news: m.news }); this.ev.status('net.open'); clearInterval(this.timer); this.timer = setInterval(() => this._guestTick(), 1000); store.set('open.' + code, 1); end(null); }
        else if (this.net !== net) return;
        else if (m.t === 's') this._mirror(m.s);
        else if (m.t === 'fx') this.ev.fx(m.f);
        else if (m.t === 'want') { const mine = X.load(store.get('v.' + code + '.mine')); if (mine) wire.send(0, { t: 'give', s: mine }); }
        else if (m.t === 'end') this._lost(m.next === this.me.id ? 300 : 1800);
      });
      net.onClose = () => { if (!done) end('timeout'); else if (this.net === net) this._lost(800 + this._rank() * 1500); };
      if (this.copy) store.set('v.' + code + '.mine', this.copy);
      wire.send(0, { t: 'hello', proto: PROTO, id: this.me.id, me: this.me, rev: this.copy?.rev || 0 });
    });
  }
  _rank() { return Math.max(0, Object.keys(this.S?.players || {}).filter(i => this.S.players[i].on && i !== this.S.host).sort().indexOf(this.me.id)); }
  _mirror(raw) { const S = X.load(raw); if (!S) return; for (const i in S.players) S.players[i].on = !!raw.players?.[i]?.on; S.host = raw.host; S.ev = raw.ev; S.vote = raw.vote; S.fest = raw.fest; S.combo = raw.combo || {}; S.festIds = raw.festIds || []; this.S = S; this.ev.state(S); }
  _guestTick() { this.wire?.send(0, { t: 'hb' }); if (performance.now() - this.heard > DEAD) this._lost(500 + this._rank() * 1500); if ((this.saveT += 1) >= 5) this._save(); }
  // Host weg: alle Gäste versuchen es der Reihe nach; wer zuerst niemanden findet, führt das Tal weiter
  async _lost(delay) {
    const net = this.net; if (!net || this.role !== 'guest') return; this.net = null; clearInterval(this.timer); net.close(); this._save(); this.ev.status('net.takeover'); this.role = null; this.handover = true;
    const copy = X.load(store.get('v.' + this.S.code)) || this.S; await wait(delay); if (!this.stop) this.join(copy.code, copy);
  }

  // ---------- für alle ----------
  act(a) {
    if (!this.S) return { ok: false };
    if (this.role === 'host') { const r = X.act(this.S, this.me.id, a); if (r.ok) { this._fx(r.fx); if (a.t !== 'hit') { this._broadcast(); this.ev.state(this.S); } } return r; }
    if (!this.net) return { ok: false, why: 'net' };
    // Gast: Schläge bündeln, Wirkung sofort anzeigen
    if (a.t === 'hit') { this.hits.set(a.node, (this.hits.get(a.node) || 0) + 1); this.hitT ||= setTimeout(() => { this.hitT = 0; for (const [node, n] of this.hits) this.wire?.send(0, { t: 'a', a: { t: 'hit', node, n } }); this.hits.clear(); }, 140); }
    else this.wire.send(0, { t: 'a', a });
    const ghost = X.load(JSON.parse(JSON.stringify(this.S))); for (const i in ghost.players) ghost.players[i].on = this.S.players[i].on; ghost.ev = this.S.ev && { ...this.S.ev, ids: [...this.S.ev.ids] }; ghost.combo = JSON.parse(JSON.stringify(this.S.combo)); ghost.vote = this.S.vote && { ...this.S.vote, v: { ...this.S.vote.v } };
    const r = X.act(ghost, this.me.id, a); if (r.ok) { this.S = { ...ghost, host: this.S.host }; if (r.fx) this.ev.fx(r.fx); this.ev.state(this.S); } return r;
  }
  leave() {
    this.stop = true; clearInterval(this.timer); if (!this.S) return;
    if (this.role === 'host') { X.part(this.S, this.me.id); const next = [...this.guests.values()].map(g => g.pid).filter(Boolean).sort()[0]; this._save(); this._broadcast(); for (const id of this.guests.keys()) this.wire?.send(id, { t: 'end', next }); }
    else { this._save(); this.wire?.send(0, { t: 'bye' }); }
    const net = this.net; this.net = null; if (net) setTimeout(() => net.close(), 80);
  }
}
