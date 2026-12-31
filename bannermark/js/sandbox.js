// Sandbox: Befehle, die eine Partie frei umbauen. Ohne DOM und bitgenau wie sim.js; läuft wie alles nur über act(): { c: 'sand', k: …, … }.
// Wirkt nur, wenn die Partie als Sandbox begonnen hat (cfg.sand). Das Netzspiel startet nie so, und normale Partien lehnen ab.
// cfg.sand = { me: Platz des Spielers, bare: 1 = leere Karte ohne Startdorf }   W.sb = { hour: null | 0…1 }   p.ch.inf = unbegrenzte Rohstoffe, p.ch.fast = sofort fertig (sonst wie der Cheat)
import { C, UNITS, BUILDINGS, FACTIONS, SPOT, TECH, LAST, UPS, hero } from './data.js'; import { instead, troopsOf } from './nation.js'; import { trigger, KINDS } from './events.js'; import { D8 } from './sim.js';
export const SAND_MAX = 1200, FULL = 9999, ALL = -1;      // so viele Figuren höchstens · Vorrat bei „unbegrenzt“
const num = (v, d = 0) => (typeof v === 'number' && Number.isFinite(v) ? v : d), own = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k), no = (why = 'no') => ({ ok: false, why }), yes = o => ({ ok: true, ...o }), clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
// ---------- Was es zu setzen gibt: alles aus den Daten, damit neue Einheiten, Gebäude und Vorkommen von selbst erscheinen ----------
const wild = k => UNITS[k].tags.some(q => q === 'beast' || q === 'outlaw');
export const sideOk = (W, p) => p === 'w' || (Number.isInteger(p) && p >= 0 && p < W.P.length);
export function unitsOf(f) { return Object.keys(UNITS).filter(k => { const u = UNITS[k]; if (u.test) return false; if (f == null) return wild(k); if (wild(k) || k === 'wagon' || k === 'pathr') return false; if (k === 'yurt') return !!FACTIONS[f].mod.yurt; if (k === 'zelt') return !!FACTIONS[f].mod.tent; if (/^f\d/.test(k) || u.f != null) return u.f === f || k === FACTIONS[f].unit || !!troopsOf(f)?.units.includes(k); return instead(k, f) === k; }); }
export const housesOf = f => (f == null ? [] : Object.keys(BUILDINGS).filter(k => k !== 'work' && !BUILDINGS[k].neutral));
export const spotKinds = () => Object.keys(SPOT).map(Number);
export const eventKinds = () => KINDS.slice();
// ---------- Prüfungen (auch für die Vorschau) ----------
export function unitWhy(W, p, t, x, y) { if (!sideOk(W, p) || !own(UNITS, t)) return 'no'; const N = W.N, X = Math.floor(x / C), Y = Math.floor(y / C); if (X < 1 || Y < 1 || X > N - 2 || Y > N - 2) return 'edge'; const c = Y * N + X; if (UNITS[t].air) return null; if (UNITS[t].tags[0] === 'ship') return W.sm[c] && !W.sea.block[c] ? null : 'deep'; return W.pf.pass(c, W.team(p)) ? null : W.ter[c] === 1 && !W.deck[c] ? 'water' : W.ter[c] === 3 ? 'rock' : 'taken'; }
// Plätze für n Figuren um (x, y): ein Block, der in Richtung d schaut
export function block(t, n, x, y, d = 0) { const r = UNITS[t].r || .3, g = Math.max(.72, r * 2 + .18), w = Math.ceil(Math.sqrt(n * 1.8)), h = Math.ceil(n / w), [fx, fy] = D8[d & 7], o = []; for (let i = 0; i < n; i++) { const j = (i / w) | 0, m = j === h - 1 ? n - j * w : w, s = (i % w - (m - 1) / 2) * g, b = (j - (h - 1) / 2) * g; o.push([x - fy * s - fx * b, y + fx * s - fy * b]); } return o; }
// Zellen eines runden Pinsels. R = 0 ist eine Zelle
export function disc(N, X, Y, R) { const o = []; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) if (i * i + j * j <= (R + .35) * (R + .35)) { const x = X + i, y = Y + j; if (x > 1 && y > 1 && x < N - 2 && y < N - 2) o.push(y * N + x); } return o; }
// Wild und Fisch stehen einzeln, Beeren und Adern dicht: so viele Zellen eines Pinsels tragen etwas
const thin = (r, c, N, R) => R < 1 || (r === 5 || r === 6 ? (c % N) % 2 === 0 && ((c / N) | 0) % 2 === 0 : true);
export function spotWhy(W, r, c) { if (W.res[c]) return 'res'; if (r === 6) return W.sm[c] && !W.deck[c] ? null : 'deep'; if (W.ter[c]) return W.ter[c] === 3 ? 'rock' : 'water'; if (W.occ[c] || W.pf.block[c]) return 'taken'; return r !== 5 && W.way[c] ? 'route' : null; }
export const spotCells = (W, r, X, Y, R) => { const L = disc(W.N, X, Y, R), o = L.filter(c => thin(r, c, W.N, R)); return o.length ? o : L.filter(c => c === Y * W.N + X); };
// ---------- Beginn ----------
export function open(W) { W.sb = { hour: null }; for (const p of W.P) { p.ch = { inf: 1, fast: 1, pop: 1, see: p.i === W.cfg.sand.me ? 1 : 0 }; p.cheated = 1; W._cap(p); } }
export function beat(W) { for (const p of W.P) if (p.ch?.inf) for (let i = 0; i < 4; i++) p.res[i] = FULL; for (const b of W.B) if (!b.done && !b.dead && !b.pack && W.P[b.p]?.ch?.fast) { b.hp = W.maxHp(b); W._finish(b); } }      // Baustellen sind sofort fertig
const fade = (W, u) => { W._drop(u); u.dead = true; W.id.delete(u.id); W.ev.push(['fade', u.id]); };
const free = b => b.p >= 0 || b.t === 'bridge';
// Nach einer Änderung: Verzeichnisse und Sicht neu, auch wenn die Zeit steht
const fresh = W => { W.U = W.U.filter(u => !u.dead); W.B = W.B.filter(b => !b.dead); for (const p of W.P) W._cap(p); W._bins(); for (let i = 0; i < W.P.length; i++) W._fog(i); };
export function sand(W, pi, a) {
  if (!W.cfg.sand) return no('off'); const N = W.N, M = N * C, x = clamp(num(a.x), 0, M), y = clamp(num(a.y), 0, M), P = a.p === 'w' ? W.P.w : W.P[a.p];
  switch (a.k) {
    case 'unit': {
      if (!sideOk(W, a.p) || !own(UNITS, a.t) || !unitsOf(a.p === 'w' ? null : P.f).includes(a.t)) return no(); const n = hero(a.t) ? 1 : clamp(num(a.n, 1) | 0, 1, 60); if (hero(a.t)) P.back = 0; if (hero(a.t) && W.U.some(u => u.p === a.p && hero(u.t) && !u.dead)) return no('sbHero1'); const L = block(a.t, n, x, y, num(a.d) | 0).filter(q => !unitWhy(W, a.p, a.t, q[0], q[1])); if (!L.length) return no(unitWhy(W, a.p, a.t, x, y) || 'taken'); if (W.U.length + L.length > SAND_MAX) return no('sbFull');
      const [fx, fy] = D8[num(a.d) & 7], I = []; for (const [X, Y] of L) { const u = W._spawn(a.t, a.p, X, Y); u.vx = fx; u.vy = fy; u.x = u.hx = X; u.y = u.hy = Y; if (a.p !== 'w') W._ride(u); I.push(u.id); } fresh(W); return yes({ n: L.length, u: I });
    }
    case 'bld': {
      if (a.p === 'w' || !sideOk(W, a.p) || !own(BUILDINGS, a.t) || !housesOf(P.f).includes(a.t)) return no(); const d = BUILDINGS[a.t]; let X = num(a.x, -9) | 0, Y = num(a.y, -9) | 0, r = d.over || d.face ? 0 : d.gate ? num(a.r) & 1 : num(a.r) & 3, more = d.face ? { dir: num(a.d) & 7 } : a.t === 'house' ? { v: clamp(num(a.v) | 0, 0, 2) } : {};
      const why = W.check(a.p, a.t, X, Y, r); if (why) return no(why); if (d.over) { const b = W.bridgeAt(X, Y, a.p); [X, Y] = b; r = b[4]; more = { w: b[2], h: b[3], sty: P.age > 1 ? 1 : 0 }; }
      if (d.gate || d.inwall || d.wall) { const [w, h] = W.dims(a.t, r); for (let j = Y; j < Y + h; j++) for (let i = X; i < X + w; i++) { const o = W.id.get(W.occ[j * N + i]); if (o) W._swap(o); } }
      const b = W._put(a.t, a.p, X, Y, r, true, { ...more, re: 1 }); W._finish(b); delete b.re; if (UPS[a.t] && a.lv) { b.lv = clamp(num(a.lv) | 0, 0, UPS[a.t].length); b.hp = W.maxHp(b); } fresh(W); return yes({ id: b.id });
    }
    case 'spot': {
      const r = num(a.r) | 0, R = clamp(num(a.R) | 0, 0, 6); if (!SPOT[r]) return no(); let n = 0, why = null; for (const c of spotCells(W, r, num(a.x, -9) | 0, num(a.y, -9) | 0, R)) { const w = spotWhy(W, r, c); if (w) { why ||= w; continue; } const m = Math.round(SPOT[r].amt * W.host.gain); if (r === 6) { W.res[c] = 6; W.amt[c] = W.amt0[c] = m; W.ev.push(['grow', c, 6]); } else if (!W._grow(c, r, m)) continue; W.fell[c] = 0; n++; }
      if (!n) return no(why || 'taken'); if (W.gone.length) { W.gone = W.gone.filter(c => !W.res[c]); } return yes({ n });
    }
    case 'del': {
      let n = 0; const kill = e => { if (e.k === 'u') { if (e.inn?.length) for (const i of e.inn) { const v = W.id.get(i); if (v) fade(W, v); } fade(W, e); } else { W._raze(e, true); const i = W.ev.findLastIndex(q => q[0] === 'raze' && q[1] === e.id); if (i >= 0) W.ev.splice(i, 1); } n++; };      // verschwindet still, ohne Einsturz
      if (a.id != null) { const e = W.id.get(num(a.id, -1)); if (!e || e.dead || (e.k === 'b' && !free(e))) return no(); kill(e); fresh(W); return yes({ n }); }
      const X = num(a.x, -9) | 0, Y = num(a.y, -9) | 0, R = clamp(num(a.R) | 0, 0, 6), S = new Set(disc(N, X, Y, R)); for (const u of W.U.slice()) if (!u.dead && !u.in && S.has(W.pf.cell(u.x, u.y))) kill(u);
      for (const c of S) { const b = W.id.get(W.occ[c]); if (b && !b.dead && free(b)) kill(b); if (W.res[c]) { W._deplete(c); n++; } } if (!n) return no('none'); W.pf.ver++; fresh(W); return yes({ n });
    }
    case 'set': { if (!['inf', 'fast', 'god', 'see'].includes(a.q)) return no(); const v = a.v ? 1 : 0; for (const p of W.P) if (a.p === ALL || p === P) (p.ch ||= {})[a.q] = v; if (a.q === 'see') for (let i = 0; i < W.P.length; i++) W._fog(i); beat(W); return yes({ on: v }); }
    case 'age': { const v = clamp(num(a.v) | 0, 0, LAST); if (!P || a.p === 'w') return no(); if (P.age === v) return yes(); P.rise = null; W._restat(P, () => { P.age = v; }); P.sum.ages[v] = W.t; W._rides(P); W._cap(P); W.ev.push(['age', P.i, v, -1, 0]); return yes(); }
    case 'tech': { if (!P || a.p === 'w') return no(); W._restat(P, () => { for (const k in TECH) { const q = TECH[k]; P.tech[k] = 1; if (q.unit) P.up[q.unit] = Math.max(P.up[q.unit] || 0, q.rank); } }); W._stone(P, W.B.find(b => b.p === P.i) || { cx: x, cy: y }); return yes(); }
    case 'ai': { if (!P || a.p === 'w' || a.p === W.cfg.sand.me) return no(); P.ai = clamp(num(a.v, -1) | 0, -1, 9); P.ad = null; return yes({ on: P.ai >= 0 }); }
    // Alle Heere marschieren auf den nächsten Feind los
    case 'war': { let n = 0; const who = W.U.filter(u => !u.dead && !u.in && u.p !== 'w' && UNITS[u.t].atk && u.t !== 'worker'); for (const p of W.P) { const L = who.filter(u => u.p === p.i); if (!L.length) continue; const g = new Map(); for (const u of L) { let b = null, bd = 1e12; for (const e of who) if (W.foe(p.i, e.p)) { const d = (e.x - u.x) ** 2 + (e.y - u.y) ** 2; if (d < bd) { bd = d; b = e; } } if (!b) for (const e of W.B) if (!e.dead && W.foe(p.i, e.p)) { const d = (e.cx - u.x) ** 2 + (e.cy - u.y) ** 2; if (d < bd) { bd = d; b = e; } } if (b) { const q = g.get(b.p) || [[], 0, 0]; q[0].push(u); q[1] += b.cx ?? b.x; q[2] += b.cy ?? b.y; g.set(b.p, q); n++; } } for (const [U, X, Y] of g.values()) W._group(U, X / U.length, Y / U.length, 'amove', false, 0); } return n ? yes({ n }) : no('sbNoFoe'); }
    case 'hour': W.sb.hour = a.v == null ? null : clamp(num(a.v), 0, 1); return yes();
    case 'rain': W.rain = a.v ? 1 : 0; if (!W.rain) W.E.cur = W.E.cur.filter(e => e.k !== 'storm'); return yes({ on: W.rain });
    case 'event': { if (!KINDS.includes(a.e)) return no(); if (a.e === 'flood' && !W.ter.some(t => t === 2)) return no('sbNoFord'); if (W.E.cur.length > 11) return no('busy'); if (!trigger(W, a.e)) return no('sbNoEv'); const e = W.E.cur[W.E.cur.length - 1], s = W.t + 40, q = W.ev[W.ev.length - 1]; if (e.t0 > s) { e.t1 -= e.t0 - s; e.t0 = s; if (q?.[0] === 'event') q[6] = 4; } return yes(); }      // kurze Vorwarnung statt fast einer Minute
    case 'calm': for (const e of W.E.cur) { e.t1 = Math.min(e.t1, W.t); if (e.t0) e.t0 = Math.min(e.t0, W.t); } W.E.burn = []; return yes();
    default: return no();
  }
}
