// Verbindung zwischen den Browsern, gleiche Bauart wie crate/js/coop.js: PeerJS (WebRTC direkt, Vermittlung über den öffentlichen PeerJS-Dienst)
// oder BroadcastChannel für zwei Tabs und Tests (?net=local). Beide liefern: host(code) · join(code) · send(id, text) · close(id?) · onOpen/onText/onClose.
const PEER_URL = 'https://cdn.jsdelivr.net/npm/peerjs@1.5.4/+esm', PREFIX = 'bannermark-';
const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789', CHUNK = 15000;
export const newCode = () => Array.from(crypto.getRandomValues(new Uint8Array(5)), b => ABC[b % 32]).join('');
export const cleanCode = s => String(s || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 5);

export class PeerNet {
  async _lib() { return (PeerNet.lib ||= (await import(PEER_URL)).Peer); }
  async host(code) {
    const Peer = await this._lib(); this.conns = new Map(); this.n = 0;
    await new Promise((res, rej) => {
      let up = false; const p = this.peer = new Peer(PREFIX + code, { debug: 0 }), to = setTimeout(() => { if (!up) { p.destroy(); rej(new Error('net')); } }, 15000);
      p.on('open', () => { up = true; clearTimeout(to); res(); });
      p.on('error', e => { if (up) { if (e.type === 'unavailable-id') this.onTaken?.(); } else { clearTimeout(to); p.destroy(); rej(new Error(e.type === 'unavailable-id' ? 'taken' : 'net')); } });
      p.on('disconnected', () => { if (up && !p.destroyed) setTimeout(() => { if (!p.destroyed && p.disconnected) p.reconnect(); }, 1500); });
      p.on('connection', c => c.on('open', () => { const id = ++this.n; this.conns.set(id, c); c.on('data', d => this.onText?.(id, d)); c.on('close', () => { if (this.conns.delete(id)) this.onClose?.(id); }); this.onOpen?.(id); }));
    });
  }
  async join(code) {
    const Peer = await this._lib(); this.conns = new Map();
    await new Promise((res, rej) => {
      let up = false; const p = this.peer = new Peer({ debug: 0 });
      const fail = why => { if (up) return; up = true; clearTimeout(to); p.destroy(); rej(new Error(why)); }, to = setTimeout(() => fail('timeout'), 12000);
      p.on('error', e => fail(e.type === 'peer-unavailable' ? 'notfound' : 'net'));
      p.on('open', () => {
        const c = p.connect(PREFIX + code, { reliable: true, serialization: 'raw' });
        c.on('open', () => { if (up) return; up = true; clearTimeout(to); this.conns.set(0, c); c.on('data', d => this.onText?.(0, d)); c.on('close', () => { if (this.conns.delete(0)) this.onClose?.(0); }); res(); });
      });
    });
  }
  send(id, s) { const c = this.conns?.get(id); if (c?.open) try { c.send(s); } catch { /* Kanal zu */ } }
  close(id) {
    if (id != null) { const c = this.conns?.get(id); this.conns?.delete(id); c?.close(); return; }
    for (const c of this.conns?.values() || []) try { c.close(); } catch { /* egal */ }
    this.conns?.clear(); this.peer?.destroy();
  }
}
// Zwei Tabs im selben Browser; „lock“ bildet nach, dass ein Code nur einen Host haben kann
export class LocalNet {
  async host(code) {
    if (navigator.locks) { const got = await new Promise(r => navigator.locks.request('bannermark-' + code, { ifAvailable: true }, l => { r(!!l); return l ? new Promise(f => { this.unlock = f; }) : null; })); if (!got) throw new Error('taken'); }
    this.ch = new BroadcastChannel('bannermark-' + code); this.conns = new Map(); this.n = 0; this.me = 'host';
    this.ch.onmessage = ({ data: m }) => {
      if (m.to !== 'host') return;
      if (m.k === 'open') { const id = ++this.n; this.conns.set(id, m.from); this.ch.postMessage({ k: 'ok', to: m.from }); this.onOpen?.(id); return; }
      const id = [...this.conns].find(([, x]) => x === m.from)?.[0]; if (id == null) return;
      if (m.k === 'msg') this.onText?.(id, m.d); else if (m.k === 'close') { this.conns.delete(id); this.onClose?.(id); }
    };
  }
  join(code) {
    this.ch = new BroadcastChannel('bannermark-' + code); this.conns = new Map(); this.me = 'g' + Math.random().toString(36).slice(2);
    return new Promise((res, rej) => {
      const to = setTimeout(() => { this.ch.close(); rej(new Error('notfound')); }, 900);
      this.ch.onmessage = ({ data: m }) => {
        if (m.to !== this.me) return;
        if (m.k === 'ok') { clearTimeout(to); this.conns.set(0, 'host'); res(); } else if (m.k === 'msg') this.onText?.(0, m.d); else if (m.k === 'close') { this.conns.delete(0); this.onClose?.(0); }
      };
      this.ch.postMessage({ k: 'open', from: this.me, to: 'host' });
    });
  }
  send(id, s) { const to = this.conns?.get(id); if (to) this.ch.postMessage({ k: 'msg', from: this.me, to, d: s }); }
  close(id) {
    for (const i of id != null ? [id] : [...(this.conns?.keys() || [])]) { const to = this.conns.get(i); if (to) this.ch.postMessage({ k: 'close', from: this.me, to }); this.conns.delete(i); }
    if (id == null) { this.unlock?.(); const c = this.ch; setTimeout(() => c?.close(), 50); }
  }
}
// Große Nachrichten (Spielstand) in Stücken. Riesige Partien zu acht brauchen gut 100 davon (1,5 Mio. Zeichen)
const MAXN = 400;
export class Wire {
  constructor(net, on) { this.net = net; this.parts = new Map(); net.onText = (id, s) => { const m = this._in(id, s); if (m) on(id, m); }; }
  send(id, m) {
    const s = JSON.stringify(m); if (s.length <= CHUNK) return this.net.send(id, s);
    const k = Math.random().toString(36).slice(2, 8), n = Math.ceil(s.length / CHUNK); for (let i = 0; i < n; i++) this.net.send(id, JSON.stringify({ t: '~', k, i, n, s: s.slice(i * CHUNK, (i + 1) * CHUNK) }));
  }
  _in(id, s) {
    if (typeof s !== 'string' || s.length > CHUNK * 2.5) return null; let m; try { m = JSON.parse(s); } catch { return null; } if (!m || typeof m !== 'object') return null;
    if (m.t !== '~') return m; if (!(m.n > 0 && m.n <= MAXN && m.i >= 0 && m.i < m.n)) return null;
    const key = id + ':' + m.k; let b = this.parts.get(key); if (!b) { if (this.parts.size > 20) this.parts.clear(); this.parts.set(key, b = []); } b[m.i] = String(m.s); if (b.filter(x => x != null).length < m.n) return null;
    this.parts.delete(key); try { return JSON.parse(b.join('')); } catch { return null; }
  }
}
