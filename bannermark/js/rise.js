// Aufstieg ins nächste Zeitalter: Fortschritt starten statt bauen, die gewählten Vorteile (Große Werke) und die freiwillige Aufgabe dazu. DOM-frei und bitgleich wie sim.js.
// p.rise = null | { s Stufe, path 0–2, w Sekunden bisher, W Sekunden insgesamt, c bezahlter Preis } · p.wk = [[Stufe, Weg], …] fertige Vorteile · p.pk = [Handel, Wissen, Krieg] erfüllte Aufgaben mit dauerhaftem Lohn
// p.task = null | { s Stufe, path, k Art, n geschafft, m nötig, b Zählerstand am Anfang, T letzter Takt (0 = endet mit dem Aufstieg), rw 0 Rest halbiert, 1 dauerhafter Zusatz, ok 0 läuft, 1 geschafft, -1 vorbei, off ruht nach Abbruch, x, y, r, id }
import { UNITS, FACTIONS, WORKS, STEP_TIME, LAST, UPS, CAMPS, hero } from './data.js'; import { rnd, dist, clamp } from './num.js'; import { HZ, XP } from './sim.js'; import { lineup } from './nation.js';
export const PERK = { gather: .03, tech: .05, train: .05 }, HOLD = 120;      // Zusatz je Aufgabe: Sammeln, Forschungskosten, Ausbildung · Sekunden am Markstein
export const fresh = p => { p.rise = null; p.wk = []; p.pk = [0, 0, 0]; p.task = null; };
// ---------- Vorteile ----------
export const merits = p => (p.wk || []).map(([s, w]) => WORKS[s][w].eff);
// Zusätze zu p.eff: quick = Tempo je Einheit, qk = für alle Truppen, arr = Pfeile an Hallen und Burgen, far = Sicht der Hallen
export function boost(p, e, W) {
  e.quick = {}; e.qk = 1; e.arr = 0; e.far = 0; for (const w of W) { if (w.train) for (const k of lineup(w.train, p.f)) e.quick[k] = (e.quick[k] || 1) * (w.fast || 1); if (w.arrows) e.arr += w.arrows; if (w.far) e.far = Math.max(e.far, w.far); }
  const [a, b, c] = p.pk || [0, 0, 0]; e.gather *= 1 + PERK.gather * a; e.techCost *= 1 - PERK.tech * b; e.qk += PERK.train * c;
}
export const quick = (p, t) => (p.eff.quick?.[t] || 1) * (t === 'worker' ? 1 : p.eff.qk || 1);
// ---------- Starten, Abbrechen, Fertigwerden ----------
export const seat = (W, p) => W.B.find(b => b.p === p.i && b.done && !b.dead && (b.t === 'hall' || b.t === 'castle')) || null;      // hier läuft der Fortschritt
export const riseWhy = (W, p) => (p.age >= LAST ? 'max' : p.rise ? 'rising' : seat(W, p) ? '' : 'needSeat');
export const pace = (W, p) => (FACTIONS[p.f].mod.monu || 1) * (p.ch?.fast ? 15 : 1);
export const left = (W, p) => (p.rise ? Math.max(0, p.rise.W - p.rise.w) / pace(W, p) : 0);
export function start(W, p, w) {
  const why = riseWhy(W, p), c = why ? null : W.cost(p, 'w'); if (why) return why; if (!W.can(p, c)) return 'poor'; const path = clamp(w, 0, 2); W._pay(p, c); p.rise = { s: p.age, path, w: 0, W: STEP_TIME[p.age], c };
  const q = p.task; if (q?.s !== p.age) p.task = choose(W, p, path); else if (!q.ok) { q.off = 0; q.path = path; if (q.b != null) q.b = count(p, q) - q.n; if (q.T) q.T = W.t + limit(p, q) * HZ; }      // wieder gestartet: dieselbe Aufgabe, kein neues Los
  W.ev.push(['rise', p.i, p.age, path]); return '';
}
export function stop(W, p) { const r = p.rise; if (!r) return false; W._pay(p, r.c, -1 * (1 - r.w / r.W * .5)); p.rise = null; if (p.task && !p.task.ok) p.task.off = 1; W.ev.push(['unrise', p.i]); return true; }      // Rückzahlung wie bei einer Baustelle
export function finish(W, p) {
  const r = p.rise, h = seat(W, p); p.rise = null; if (p.task && !p.task.ok && !p.task.rw) p.task = null;
  W._restat(p, () => { p.wk.push([r.s, r.path]); p.age = Math.max(p.age, Math.min(LAST, r.s + 1)); }); p.sum.ages[p.age] = W.t; W._xp(p, r.c.reduce((a, b) => a + b, 0) * XP.build + XP.age); W.ev.push(['age', p.i, p.age, r.path, h ? h.id : 0]); W._rides(p);
}
// Jeden Takt, nach allen Gebäuden
export function rising(W) { if (W.over) return; for (const p of W.P) { if (!p.alive) continue; if (p.task && !p.task.ok && !p.task.off) follow(W, p, p.task); const r = p.rise; if (!r || !seat(W, p)) continue; r.w += pace(W, p) / HZ; if (r.w >= r.W) finish(W, p); } }
// ---------- Aufgabe ----------
const FITS = { mark: 0, got: 0, chest: 1, up: 1, kill: 2, train: 2 }, MIL = ['barracks', 'range', 'stable', 'siege', 'castle'], soldier = k => UNITS[k].atk > 0 && k !== 'worker' && k !== 'scout' && !hero(k), step = (v, k) => Math.max(1, Math.round(v / k)) * k;
const count = (p, q) => (q.k === 'got' ? Math.floor(p.sum.got[q.r]) : q.k === 'kill' ? p.sum.kill : p.sum.loot), limit = (p, q) => (q.k === 'mark' ? 360 : q.k === 'kill' || q.k === 'chest' ? 240 : p.rise.W + 60);
// Nur, was von hier aus zu Fuß geht und gerade möglich ist. Bekannt sein muss nur, wohin der Klick springt
function choose(W, p, path) {
  const u = W.U.find(v => v.p === p.i && !v.dead && !v.in && !W.ship(v)), h = seat(W, p), me = u ? W.regOf(u) : 0, L = [], at = (x, y) => W.pf.cell(x, y), land = (x, y) => me && W.reg[at(x, y)] === me, seen = (x, y) => W.vis[p.i][at(x, y)] > 0, D = (x, y) => dist(x, y, h.cx, h.cy), near = (A, f) => A.reduce((b, q) => (!b || f(q) < f(b) ? q : b), null);
  if (W.marks.length && !W.marks.some(b => b.own >= 0 && W.ally(p.i, b.own))) { const b = near(W.marks.filter(b => land(b.cx, b.cy)), b => D(b.cx, b.cy)); if (b) L.push({ k: 'mark', m: HOLD, rw: 1, x: b.cx, y: b.cy }); }
  const camp = near(W.chests.filter(c => !c.got && c.g?.length > 1 && c.k !== 'merc' && (c.lv | 0) <= p.age && CAMPS[c.lv | 0] && W.finds(p.i, c) && seen(c.x, c.y) && land(c.x, c.y)), c => D(c.x, c.y)); if (camp) L.push({ k: 'kill', m: Math.min(6, camp.g.length), rw: 1, x: camp.x, y: camp.y });
  const box = typeof p.sum.loot === 'number' && near(W.chests.filter(c => !c.got && !c.g?.length && c.k !== 'merc' && !c.hid && land(c.x, c.y) && D(c.x, c.y) < 90), c => D(c.x, c.y) + (seen(c.x, c.y) ? 0 : 40)); if (box) L.push({ k: 'chest', m: 1, rw: 1, ...(seen(box.x, box.y) ? { x: box.x, y: box.y } : {}) });
  const M = W.B.filter(b => b.p === p.i && b.done && !b.dead && MIL.includes(b.t)), sq = W.host.b[p.age] || 1, sec = STEP_TIME[p.age] / pace(W, { f: p.f }); if (M.length && p.cap - p.pop >= 3 * sq) L.push({ k: 'train', m: clamp(Math.round(sec / 25 * Math.min(3, M.length)), 2, 8) * sq, x: M[0].cx, y: M[0].cy, id: M[0].id });
  const b = W.B.find(b => { const s = b.p === p.i && b.done && !b.dead && !b.upT && (b.t === 'house' || b.t === 'tower') && UPS[b.t][b.lv | 0]; return s && p.age >= W.ageOf(p, s) && !W.lacks(p, s); }); if (b) L.push({ k: 'up', m: 1, x: b.cx, y: b.cy, id: b.id });
  const R = [0, 1, 2].filter(r => (p.rate[r] || 0) > .4), r = R.length ? R[Math.floor(rnd(W) * R.length)] : 0; L.push({ k: 'got', r, m: Math.max(100, step((p.rate[r] || 0) * sec * .8, 25)) });
  const w = q => (FITS[q.k] === path ? 3 : 1); let z = rnd(W) * L.reduce((s, q) => s + w(q), 0), q = L[L.length - 1]; for (const v of L) { z -= w(v); if (z < 0) { q = v; break; } }
  const t = { s: p.age, path, n: 0, ok: 0, off: 0, ...q }; t.rw ??= rnd(W) < .5 ? 0 : 1; if (t.k === 'got' && t.rw) t.m = step(t.m * (sec + 60) / sec * 1.2, 25); if (['got', 'kill', 'chest'].includes(t.k)) t.b = count(p, t); t.T = t.rw ? W.t + limit(p, t) * HZ : 0; return t;
}
function follow(W, p, q) {
  if (q.b != null) q.n = Math.min(q.m, Math.max(0, count(p, q) - q.b)); else if (q.k === 'mark') { if (W.t % HZ === 0 && W.marks.some(b => b.own >= 0 && W.ally(p.i, b.own))) q.n++; }
  else for (const e of W.ev) if (q.k === 'train' ? e[0] === 'born' && e[2] === p.i && soldier(e[3]) : e[0] === 'up' && W.id.get(e[1])?.p === p.i) q.n = Math.min(q.m, q.n + 1);
  if (q.n >= q.m) { q.ok = 1; if (q.rw) W._restat(p, () => { p.pk[q.path]++; }); else if (p.rise) p.rise.w += (p.rise.W - p.rise.w) * .5; W.ev.push(['task', p.i, 1, q.rw, q.path]); } else if (q.T && W.t >= q.T) { q.ok = -1; W.ev.push(['task', p.i, -1, q.rw, q.path]); }
}
// ---------- Prüfsumme und ältere Spielstände ----------
export function digest(p, m) { const r = p.rise, q = p.task; m(r ? r.w * 8 + r.s * 5 + r.path + 1 : 0); m(r ? r.W : 0); m(q ? q.path + 1 : 0); m(q ? q.n * 9 + q.ok * 4 + q.rw * 2 + q.off + q.m * 31 : 0); for (const [s, w] of p.wk || []) m(s * 3 + w + 1); for (const v of p.pk || []) m(v); }
// Stände von früher: fertige Große Werke werden zu Vorteilen (das Gebäude bleibt als Bau ohne Zusatzwirkung stehen), Baustellen zum laufenden Fortschritt. Abgerissene hatten ihren Vorteil schon verloren
export function adopt(W) {
  for (const p of W.P) { if (p.wk) continue; fresh(p); const G = W.B.filter(b => b.p === p.i && b.t === 'work' && !b.dead); for (const b of G) { if (b.done) { if (!p.wk.some(q => q[0] === b.step)) p.wk.push([b.step, b.path]); continue; } if (!p.rise) p.rise = { s: b.step, path: b.path, w: clamp(b.pr, 0, 1) * STEP_TIME[b.step], W: STEP_TIME[b.step], c: W.cost2(b) }; W._clearB(b); b.dead = true; W.id.delete(b.id); } p.wk.sort((a, b) => a[0] - b[0]); const h = {}; for (const k in p.st) h[k] = p.st[k].hp; W._stats(p); for (const u of W.U) if (u.p === p.i && h[u.t] > 0) u.hp *= p.st[u.t].hp / h[u.t]; }      // Leben im gleichen Verhältnis: die Völker haben inzwischen eigene Werte
  W.B = W.B.filter(b => !b.dead);
}
