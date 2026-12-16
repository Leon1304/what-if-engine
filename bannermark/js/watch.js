// Bewachen und Erkunden: Befehle, die laufen, bis ein neuer kommt. Läuft im Gleichschritt auf allen Rechnern (kein Math.random, sin, cos).
// Bewacht werden Brücken (am eigenen Kopf, quer vor der Auffahrt), Tore (innen dahinter), Gebäude (auf der Seite zum Feind), Truppen (Geleit läuft mit) und freie Plätze.
// Befehl u.o = { k: 'watch', x, y, fx, fy: Posten und Blick, wx, wy: Mitte, R: so weit greifen sie ein, id: Ziel, es: Geleit mit Versatz ox/oy }. u.wa = was bewacht wird (Nummer, −1 = Platz)
import { C, UNITS, BUILDINGS } from './data.js'; import { dist, clamp, cos, sin, TAU, rnd } from './num.js';
export const guards = u => (UNITS[u.t].atk || UNITS[u.t].heal) && u.t !== 'worker' && u.t !== 'scout';
// Darf man e bewachen? Eigenes, Verbündetes und jede Brücke
export const worthy = (W, p, e) => !!e && !e.dead && (e.k === 'b' ? e.t === 'bridge' || e.t === 'mark' || W.ally(p, e.p) : W.ally(p, e.p));
const home = (W, p, x, y) => { let b = null, bd = 1e9; for (const h of W.B) if (h.p === p && h.t === 'hall' && !h.dead) { const d = dist(h.cx, h.cy, x, y); if (d < bd) { bd = d; b = h; } } return b; };
// Wo stehen die Wachen? { x, y, dx, dy: Mitte und Blick, w: Mann je Reihe (0 = frei), R: Umkreis, wx, wy: Mitte des Bewachten }
export function post(W, L, e, x, y) {
  const p = L[0].p; let mx = 0, my = 0; for (const u of L) { mx += u.x / L.length; my += u.y / L.length; } if (e) { x = e.k === 'b' ? e.cx : e.x; y = e.k === 'b' ? e.cy : e.y; } const h = home(W, p, x, y), hx = h && h !== e ? h.cx : mx, hy = h && h !== e ? h.cy : my; let dx = x - hx, dy = y - hy, d = Math.sqrt(dx * dx + dy * dy); if (h === e && h) { dx = W.N * C / 2 - x; dy = W.N * C / 2 - y; d = Math.sqrt(dx * dx + dy * dy); } if (d < .5) { dx = 0; dy = 1; d = 1; } dx /= d; dy /= d;
  if (!e || e.k !== 'b') return { x, y, dx, dy, w: 0, R: 12, wx: x, wy: y }; const B = BUILDINGS[e.t], sea = W.ship(L[0]), land = (i, j) => { const X = Math.floor(i), Y = Math.floor(j); return X > 0 && Y > 0 && X < W.N - 1 && Y < W.N - 1 && W.ter[Y * W.N + X] === 0; };
  if (e.dg && !sea) {                                        // schräges Tor: auf der Heimseite quer zur Torachse, Blick hinaus
    const k = e.dg === 1 ? -1 : 1, s = (hx - x) * .7071 + (hy - y) * k * .7071 < 0 ? -1 : 1, nx = .7071 * s, ny = .7071 * k * s, half = C * .75, q = half + 1.4 + Math.min(3, Math.sqrt(L.length) * .32); return { x: x + nx * q, y: y + ny * q, dx: -nx, dy: -ny, w: clamp(Math.ceil(L.length / 3), 3, 9), R: half + 9, wx: x + nx * half, wy: y + ny * half };
  }
  if ((e.t === 'bridge' || B.gate) && !sea) {                // quer vor die Auffahrt, Blick hinüber
    const cx = e.x + e.w / 2, cy = e.y + e.h / 2, along = e.t === 'bridge' ? (land(e.x - 1, cy) && land(e.x + e.w, cy) ? (land(cx, e.y - 1) && land(cx, e.y + e.h) ? e.w >= e.h : true) : false) : e.h > e.w, s = along ? (hx < x ? -1 : 1) : hy < y ? -1 : 1, half = (along ? e.w : e.h) * C / 2, deep = 1.4 + Math.min(3, Math.sqrt(L.length) * .32), q = half + deep; return { x: x + (along ? s * q : 0), y: y + (along ? 0 : s * q), dx: along ? -s : 0, dy: along ? 0 : -s, w: clamp(Math.ceil(L.length / 3), 3, 9), R: half + 9, wx: x + (along ? s * half : 0), wy: y + (along ? 0 : s * half) };
  }
  const r = Math.max(e.w, e.h) * C / 2; return { x: x + dx * (r + 2.2), y: y + dy * (r + 2.2), dx, dy, w: 0, R: r + 11, wx: x, wy: y };
}
// Befehl ausführen. L = Truppen, e = Ziel oder null, f = Aufstellung
export function guard(W, L, e, x, y, f, queue) {
  if (e?.k === 'u') {                                        // Geleit: Ringe um die Truppe, der Versatz bleibt beim Laufen gleich
    L = L.filter(u => u !== e); if (!L.length) return false; const big = UNITS[e.t].r + (UNITS[e.t].hull || 0); let i = 0; for (let j = 0; i < L.length; j++) { const gap = W.ship(L[i]) ? 4.6 : 1.15, r = (W.ship(L[i]) ? 4.5 : 1.5) + big + j * gap, n = Math.min(L.length - i, Math.max(3, Math.floor(TAU * r / gap))); for (let k = 0; k < n; k++) { const u = L[i++], a = (k + .5) / n * TAU, c = cos(a), s = sin(a); W._order(u, { k: 'watch', id: e.id, es: 1, ox: c * r, oy: s * r, fx: c, fy: s, R: 11, fm: 0 }, queue); } } return true;
  }
  const q = post(W, L, e, x, y); W._group(L, q.x, q.y, 'watch', queue, f, { dx: q.dx, dy: q.dy, w: q.w, wt: { id: e ? e.id : 0, wx: q.wx, wy: q.wy, R: q.R } }); return true;
}
// Ein Takt auf Wache
export function watch(W, u, o, s, d, spd) {
  const e = o.id ? W.id.get(o.id) : null; let X = o.x, Y = o.y, x = o.wx, y = o.wy; if (o.id && (!e || e.dead)) { if (o.es) return W._next(u); o.id = 0; u.wa = -1; }
  if (o.es) { if (e.in) return; const T = W.pt(u), pf = W.pfo(u), M = W.N * C - 1, go = W.t - (e.mvd ?? -99) < 4 ? 1.1 : 0; x = e.x; y = e.y; X = clamp(x + o.ox + (e.vx || 0) * go, 1, M); Y = clamp(y + o.oy + (e.vy || 0) * go, 1, M); const c = pf.cell(X, Y); if (!pf.pass(c, T) || W.regs(u)[c] !== W.regOf(u)) { X = x; Y = y; } }
  if (d.heal && W._heal(u, s, d, true)) return;
  if (d.atk) { const t = W._target(u, s, d, Math.max(s.rng + 1, 8)); if (t) { const D = t.k === 'b' ? dist(t.cx, t.cy, x, y) : dist(t.x, t.y, x, y), chase = u.st !== 2 && D < o.R && dist(u.x, u.y, x, y) < o.R + 4; if ((chase || D < o.R + s.rng) && W._fight(u, t, s, chase)) return; if (!chase) u.tgt = 0; } }
  const D = dist(u.x, u.y, X, Y); if (D > (u.wm ? .4 : o.es ? 1.5 : 1)) { u.wm = 1; if (u.mv && o.es) u.mv.soft = 2.5; if (!W.go(u, X, Y, .35, null, o.es && D < 3 && W.t - (e.mvd ?? -99) < 4 ? Math.min(spd, W.P[e.p].st[e.t].spd * 1.1) : spd)) return; }
  u.wm = 0; u.mv = null; u.act = 0; if (o.fx != null) { u.vx = o.fx; u.vy = o.fy; }
}
// Erkunden: unbekannte Gegenden ablaufen, Schätze einsammeln, vor Feinden ausweichen. Ist alles gesehen, endet der Befehl
export function roam(W, u, o, spd) {
  const N = W.N, v = W.vis[u.p], R = W.regs(u), me = W.regOf(u), pf = W.pfo(u), T = W.pt(u); if ((W.t + u.id) % 5 === 0 && W.t > (o.fl || 0)) { let f = null, bd = 1e9; W.near(u.x, u.y, 7.5, (q, D) => { if (D < bd && W.foe(u.p, q.p) && UNITS[q.t].atk && q.t !== 'worker' && q.t !== 'scout' && (UNITS[q.t].rng || UNITS[q.t].tags.includes('cav') || D < 9)) { bd = D; f = q; } }); if (f) { o.fl = W.t + 40; const D = Math.sqrt(bd) || 1, q = W.reachable(u, clamp(u.x + (u.x - f.x) / D * 12, 2, N * C - 2), clamp(u.y + (u.y - f.y) / D * 12, 2, N * C - 2)); o.x = q[0]; o.y = q[1]; u.mv = null; } }
  if (o.x == null || W.t > (o.T || 0)) {
    o.T = W.t + 450; u.mv = null; const ch = W.ship(u) ? null : W.chests.filter(c => !c.got && v[pf.cell(c.x, c.y)] && W.finds(u.p, c) && !c.g?.length && c.k !== 'merc' && R[pf.cell(c.x, c.y)] === me).sort((a, b) => dist(a.x, a.y, u.x, u.y) - dist(b.x, b.y, u.x, u.y))[0]; if (ch && dist(ch.x, ch.y, u.x, u.y) < 40) { o.x = ch.x; o.y = ch.y; }
    else { let b = -1, bd = 1e9; for (let k = 0; k < 70; k++) { const X = 3 + Math.floor(rnd(W) * (N - 6)), Y = 3 + Math.floor(rnd(W) * (N - 6)), c = Y * N + X; if (v[c] || R[c] !== me || !pf.pass(c, T)) continue; const D = dist((X + .5) * C, (Y + .5) * C, u.x, u.y); if (D < bd) { bd = D; b = c; } } if (b < 0) { o.no = (o.no || 0) + 1; o.x = null; o.T = 0; if (o.no > 6) { W.ev.push(['roamed', u.p, u.id]); W._next(u); } return; } o.no = 0; o.x = (b % N + .5) * C; o.y = (((b / N) | 0) + .5) * C; }
  }
  if (W.go(u, o.x, o.y, .6, null, spd) || ((W.t + u.id) % 10 === 0 && W.t > (o.fl || 0) && v[pf.cell(o.x, o.y)] && !W.chests.some(c => !c.got && dist(c.x, c.y, o.x, o.y) < 1))) { o.x = null; o.T = 0; }
}
