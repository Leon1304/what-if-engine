// Eine laufende Partie: taktet die Simulation und führt Befehle aus. Allein sofort; im Netz gibt der Gastgeber die Reihenfolge vor (Lockstep):
// Er bündelt alle Befehle je Runde (2 Takte) und schickt sie an alle. Jeder rechnet dieselbe Welt, Prüfsummen fallen auf, dann kommt ein Abgleich.
import { World, HZ, RULES } from './sim.js'; import { PeerNet, LocalNet, Wire, newCode } from './net.js';
export const TURN = 2, SPEEDS = [.5, 1, 1.5, 2, 3];
// Höchstens so viele Millisekunden Takte je Bild (mindestens ein Takt). Kommt die Rechnung nicht mehr mit (riesige Schlacht, schwaches Gerät, hohe Geschwindigkeit),
// läuft das Spiel langsamer, statt mehrere Takte in ein Bild zu stopfen und zu stocken. Die Takte selbst bleiben dieselben
export const BUDGET = 40; const now = () => performance.now();
export class Session {
  constructor(W, me, o = {}) { this.W = W; this.me = me; this.o = o; this.acc = 0; this.speed = 1; this.paused = false; this.net = o.net || null; this.role = o.role || 'solo'; this.turn = 0; this.q = []; this.buf = new Map(); this.sums = new Map(); this.step = 0; this.wait = 0; }
  send(a) { if (this.role === 'solo') { const r = this.W.act(this.me, a); this.onResult?.(this.me, a, r); return r; } if (this.role === 'host') this.q.push([this.me, a]); else this.net.send(0, { t: 'c', a }); return { ok: true, later: true }; }
  _apply(L) { for (const [p, a] of L) { if (p < 0) { if (a.c === 'ai' && this.W.P[a.p]) { this.W.P[a.p].ai = a.lv; this.W.P[a.p].ad = null; } if (a.c === 'name' && this.W.P[a.p]) this.W.P[a.p].name = a.n; continue; } const r = this.W.act(p, a); this.onResult?.(p, a, r); } }
  // Befehle melden ihre Ereignisse zwischen zwei Takten; tick() leert die Liste, darum kommen sie hier wieder davor
  _tick() { const W = this.W, L = W.ev.splice(0); W.tick(); if (L.length) W.ev.unshift(...L); this.onTick?.(); W.ev.length = 0; }
  // dt in Sekunden; gibt den Anteil bis zum nächsten Takt zurück (für weiche Bewegungen)
  pump(dt) {
    if (this.role === 'guest') return this._guest(dt); if (this.paused) return Math.min(1, this.acc); this.acc += Math.min(dt, .25) * HZ * this.speed; let n = 0; const t0 = now(); while (this.acc >= 1 && n++ < 8) { if (n > 1 && now() - t0 > BUDGET) break; if (this.role === 'host' && this.W.t % TURN === 0) { const L = this.q.splice(0, 80), T = { t: 's', n: this.turn, L }; if (this.turn % 25 === 0) { this.sums.set(this.turn, this.W.sum()); if (this.sums.size > 12) this.sums.delete(this.sums.keys().next().value); } this.cast(T); this._apply(L); this.turn++; if (this.resync) this._snap(); } this._tick(); this.acc--; } if (this.acc > 2) this.acc = 1; return Math.min(1, this.acc);
  }
  _guest(dt) {
    const have = this.buf.size; if (!have && this.step === 0) { this.wait += dt; this.onWait?.(this.wait > 1.5 && !this.paused); return 1; } this.wait = 0; this.onWait?.(false); const fast = have > 12 ? 4 : have > 4 ? 1.5 : have > 2 ? 1.12 : have < 2 ? .94 : 1; this.acc += Math.min(dt, .25) * HZ * this.speed * fast; let n = 0; const t0 = now(); while (this.acc >= 1 && n++ < 30) { if (n > 1 && now() - t0 > BUDGET * 2) break; if (this.step === 0) { const L = this.buf.get(this.turn); if (!L) { this.acc = Math.min(this.acc, 1); return 1; } this.buf.delete(this.turn); if (this.turn % 25 === 0) this.net.send(0, { t: 'sum', n: this.turn, s: this.W.sum() }); this._apply(L); this.turn++; this.step = TURN; } this._tick(); this.step--; this.acc--; } return Math.min(1, this.acc);
  }
  cast(m) { for (const g of this.o.guests?.values() || []) if (g.in) this.net.send(g.id, m); }
  // Abgleich: alle laden denselben Stand. k = Takte, die in der laufenden Runde noch fehlen: Kommt jemand zurück (only), fällt das zwischen zwei Bilder, also auch mitten in eine Runde oder an ihr Ende
  _snap(only) { const s = this.W.save(), m = { t: 'snap', n: this.turn, s, k: only ? this.W.t % TURN : TURN }; this.resync = false; if (only) { const g = only; this.net.send(g.id, { ...m, me: g.p }); } const W = World.load(s); this.swap(W); for (const g of this.o.guests.values()) if (g.in && g !== only) this.net.send(g.id, m); }
  swap(W) { this.W = W; this.onSwap?.(W); }
  guestIn(m) { if (m.t === 's') this.buf.set(m.n, m.L); else if (m.t === 'snap') { const W = World.load(m.s); if (!W) return; if (m.me != null) this.me = m.me; for (const k of this.buf.keys()) if (k < m.n) this.buf.delete(k); this.turn = m.n; this.step = m.k ?? TURN; this.acc = 0; this.swap(W);   // der Stand ist nach den Befehlen, aber vor den Takten der Runde gesichert
 } else if (m.t === 'ctl') { this.paused = m.p; this.speed = m.v; this.onCtl?.(); } }
  hostIn(g, m) { if (m.t === 'c' && m.a && typeof m.a === 'object' && this.q.length < 400) this.q.push([g.p, m.a]); else if (m.t === 'sum') { const s = this.sums.get(m.n); if (s != null && s !== m.s && !this.resync) { this.resync = true; this.onSync?.(); } } }
  ctl() { if (this.role === 'host') this.cast({ t: 'ctl', p: this.paused, v: this.speed }); }
}
// Lobby: Gastgeber verwaltet die Plätze, Gäste wählen Volk, Farbe und Team
export class Lobby {
  constructor(local) { this.local = local; this.guests = new Map(); }
  _net() { const n = this.local ? new LocalNet() : new PeerNet(); this.raw = n; return n; }
  async host(code) { const n = this._net(); this.code = code || newCode(); this.wire = new Wire(n, (id, m) => this._fromGuest(id, m)); n.onOpen = id => this.guests.set(id, { id, p: -1, in: false, name: '' }); n.onClose = id => { const g = this.guests.get(id); this.guests.delete(id); if (g) this.onLeave?.(g); }; await n.host(this.code); this.role = 'host'; return this.code; }
  async join(code, me) { const n = this._net(); this.code = code; this.wire = new Wire(n, (id, m) => this.onMsg?.(m.t === 'lobby' && m.v !== RULES ? { t: 'old' } : m)); await n.join(code); n.onClose = () => this.onGone?.(); this.role = 'guest'; this.wire.send(0, { t: 'hi', v: RULES, ...me }); }
  send(id, m) { this.wire?.send(id, m.t === 'lobby' ? { ...m, v: RULES } : m); } all(m) { for (const g of this.guests.values()) this.wire.send(g.id, m); }
  _fromGuest(id, m) { const g = this.guests.get(id); if (g && m.t === 'hi' && m.v !== RULES) return this.wire.send(id, { t: m.v == null ? 'full' : 'old' }); if (g) this.onGuest?.(g, m); }
  close() { try { this.raw?.close(); } catch { /* schon zu */ } this.raw = this.wire = null; this.guests.clear(); }
}
