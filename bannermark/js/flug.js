// Fliegen: alles, was in der Luft ist, samt Luftabwehr. Läuft im Gleichschritt auf allen Rechnern (kein Math.random, sin, cos, hypot), ohne DOM.
// Eine Einheit fliegt, wenn sie in data.js das Feld `air` hat (Anleitung: README, „So bekommt ein Volk eine Flugeinheit“):
//   air: { h Flughöhe in Metern, turn Wendigkeit in Radiant je Sekunde, acc Sekunden bis zum vollen Tempo, wind 0–1 wie sehr Regen und Sturm sie stören,
//          att 'shot' Schuss | 'fire' Feuerstrahl | 'bomb' Abwurf, over so viele Meter fliegt sie nach dem Angriff über das Ziel hinaus (0 = bleibt darüber stehen),
//          room Halbmesser in der Luft (Flügel), sonst r · burst Flammenstöße je Strahl, wreck [Radius, Schaden] beim Aufschlag, cav 1 = lädt auch Reiter }
// Am Boden wirkende Regeln (Fallen, Tore, Posten, Wasser, Lava, Spalten, Flächentreffer) suchen über World.near: Dort stehen Flieger nicht. Sie stehen in W.AU, wer sie treffen soll, fragt hier nach.
// Felder: u.air = 1, u.al Höhe 0 (am Boden) bis 1, u.vx/vy Blick (Länge 1), u.ve Tempo, u.ov = [x, y, bis] Überflug nach einem Angriff
import { C, UNITS, BUILDINGS } from './data.js'; import { dist, clamp, hash, sin, cos, TAU, rnd } from './num.js'; import { kit } from './nation.js'; import { bias } from './tactic.js'; import { wind } from './sonder.js'; import { jump, bail } from './w2b.js';
const HZ = 10, DT = .1, EDGE = 1.2, rect = b => [b.x, b.y, b.x + b.w - 1, b.y + b.h - 1];
// LOW: darunter erreichen ihn auch Nahkämpfer · AA: Wirkung gegen Flieger · nest: Heilung am eigenen Haus (Anteil je Sekunde, Umkreis, Ruhe in Takten) · fall: Sturz eines Mannes aus voller Höhe (Anteil seines Lebens)
export const FLUG = { low: .35, climb: 1.8, tower: 1.7, bolt: 2.6, nest: [.02, 9, 60], gap: 1.05, load: 450, fall: .6, storm: .35 }, WRACK = { rng: 0, bonus: { b: 40 }, tags: [], boom: 1, area: 1.6 };
const memo = new Map(), room = u => UNITS[u.t].air.room || UNITS[u.t].r;
// Wie gut trifft diese Waffe Flieger? 0 gar nicht, 1 gewöhnlich. Ein Eintrag `aa` in den Daten geht vor
export function aa(d) { let k = memo.get(d); if (k == null) { const T = d.tags || []; k = d.aa ?? (d.arrows ? FLUG.tower : !d.rng || T.includes('torch') || !d.atk ? 0 : d.air ? (d.air.att === 'bomb' ? 0 : 1) : d.salvo ? 1.3 : d.area || d.boom || d.blast || d.pierce || d.gun ? 0 : T.includes('siege') ? (d.pow || d.vol ? 1.3 : FLUG.bolt) : 1); memo.set(d, k); } return k; }
// Kann Waffe d den Flieger e treffen? Schwebt er tief (Ein- und Ausladen), auch Schwert und Lanze, aber nichts, was an Gebäuden arbeitet
export const hits = (d, e) => (d === WRACK ? 0 : aa(d) || (e.al < FLUG.low && !d.rng && d.atk && d.only !== 'b' ? 1 : 0));
const visible = (W, p, e) => W.vis[p][W.pf.cell(e.x, e.y)] === 2, kan = (W, u, e) => (e.k === 'b' || !e.air ? true : hits(kit(u.t, W.P[u.p].f), e) > 0);
export const able = (W, u, e) => !!UNITS[u.t].atk && kan(W, u, e);
// ---------- Luftabwehr: Ziele für alles, was am Boden steht ----------
// Bester Flieger für u in Reichweite r, wenn er besser ist als das bisherige Ziel (Wert best). Geräte mit Bonus nehmen Flieger zuerst
export function seek(W, u, d, s, r, T, best) {
  const k0 = aa(d), me = W.regOf(u); let b = null; for (const e of W.AU) { if (e.dead || e.in || !W.war(T, W.P[e.p].team) || !hits(d, e)) continue; const q = dist(u.x, u.y, e.x, e.y); if (q > r || (d.min && q < d.min) || !visible(W, u.p, e)) continue; if (q > s.rng + .4 && W.regOf(e) !== me) continue;
    const k = q - (k0 > 2 ? 9 : 2.5) + (UNITS[e.t].atk ? 0 : 3) + bias(W, u, d, s, e); if (k < best) { best = k; b = e; } } return b;
}
// Nächster Flieger um (x, y) für Türme, Hallen und Pfeilreiter; bd = Quadrat des Abstands zum bisherigen Ziel e
export function turret(W, p, x, y, r, e, bd) { const T = W.P[p].team; bd *= 1.6; for (const a of W.AU) { if (a.dead || a.in || !W.war(T, W.P[a.p].team)) continue; const q = (a.x - x) * (a.x - x) + (a.y - y) * (a.y - y); if (q <= r * r && q < bd && visible(W, p, a)) { bd = q; e = a; } } return e; }
export const others = (W, p, x, y, r, L, m) => { for (const a of W.AU) if (L.length < m && !a.dead && !a.in && !L.includes(a) && W.foe(p, a.p) && dist(a.x, a.y, x, y) <= r && visible(W, p, a)) L.push(a); };
// ---------- Fliegen ----------
const rough = W => (W.rain ? 1 : wind(W) < 1 ? 1.2 : 0);
// Windrichtung, dreht sich langsam; für alle Rechner gleich
export function gust(W) { const a = (hash(Math.floor(W.t / 900), 3, W.cfg.seed | 0) + W.t % 900 / 900 * .15) * TAU; return [cos(a), sin(a)]; }
const rot = (u, X, Y, k) => { const c = u.vx * X + u.vy * Y, s = u.vx * Y - u.vy * X; if (c > 0 && Math.abs(s) <= k) { u.vx = X; u.vy = Y; return; } const q = s < 0 ? -k : k, x = u.vx - u.vy * q, y = u.vy + u.vx * q, D = Math.sqrt(x * x + y * y); u.vx = x / D; u.vy = y / D; };
// Ein Takt auf (x, y) zu, in ruhigen Bögen. true = angekommen (bis stop Meter)
export function steer(W, u, x, y, stop, spd) {
  const A = UNITS[u.t].air, M = W.N * C - EDGE; x = clamp(x, EDGE, M); y = clamp(y, EDGE, M); const dx = x - u.x, dy = y - u.y, d = Math.sqrt(dx * dx + dy * dy); if (d <= stop) { u.ve = Math.max(0, (u.ve || 0) - spd * .2); if (u.ve > .05) drift(W, u, u.vx * Math.min(u.ve * DT, d), u.vy * Math.min(u.ve * DT, d)); return true; }
  rot(u, dx / d, dy / d, A.turn * DT); const c = (u.vx * dx + u.vy * dy) / d, a = spd * DT / (A.acc || 1), want = Math.min(spd * clamp(.3 + .7 * c, .12, 1), Math.max(rough(W) ? 1.1 : .5, d * A.turn * .7), Math.sqrt(2 * spd / (A.acc || 1) * d) + .2); u.ve = clamp(want, Math.max(0, (u.ve || 0) - a * 1.6), (u.ve || 0) + a);
  const v = c > .985 ? Math.min(u.ve * DT, d) : u.ve * DT; drift(W, u, u.vx * v, u.vy * v); u.mvd = W.t; return dist(u.x, u.y, x, y) <= stop;
}
export function drift(W, u, dx, dy) { const M = W.N * C - EDGE; u.x = clamp(u.x + dx, EDGE, M); u.y = clamp(u.y + dy, EDGE, M); }
export const lift = (u, to) => { const k = DT / FLUG.climb; u.al = u.al < to ? Math.min(to, u.al + k) : Math.max(to, u.al - k); };
const face = (u, x, y) => { const dx = x - u.x, dy = y - u.y, d = Math.sqrt(dx * dx + dy * dy); if (d > .3) rot(u, dx / d, dy / d, UNITS[u.t].air.turn * DT); };
const speed = (W, u, s) => s.spd * (u.slow > W.t ? .55 : 1) * (u.ban > W.t ? 1.1 : 1) * (1 - Math.min(.6, FLUG.storm * rough(W) * (UNITS[u.t].air.wind || 0)));
// Abstand in der Luft, einmal je Takt für alle: sanft auseinander, wer steht, macht zuerst Platz
export function push(W) {
  const L = W.AU, n = L.length; for (let i = 0; i < n; i++) { const u = L[i]; if (u.dead || u.in) continue; const r = room(u); for (let j = i + 1; j < n; j++) { const v = L[j], m = (r + room(v)) * FLUG.gap; let dx = u.x - v.x, dy = u.y - v.y; if (dx > m || dx < -m || dy > m || dy < -m || v.dead || v.in) continue; let d = Math.sqrt(dx * dx + dy * dy); if (d >= m) continue;
    if (d < .01) { dx = hash(u.id, v.id, 1) - .5; dy = hash(v.id, u.id, 2) - .5; d = Math.sqrt(dx * dx + dy * dy) || 1; } const k = Math.min(.2, (m - d) * .25) / d, a = u.al < .5 ? 0 : v.al < .5 ? 1.6 : u.mvd === W.t && v.mvd !== W.t ? .5 : 1, b = v.al < .5 ? 0 : u.al < .5 ? 1.6 : v.mvd === W.t && u.mvd !== W.t ? .5 : 1; for (const [w, q] of [[u, k * a], [v, -k * b]]) { drift(W, w, dx * q, dy * q); if (!w.o) { w.hx += dx * q; w.hy += dy * q; } } } }
}
// ---------- Aufstellung ----------
// Plätze [Figur, x, y, Blick x, y, Tempo]: Reihen quer zur Flugrichtung, leicht nach hinten gestaffelt (Keil), Lastträger hinten
export function layout(W, L, x, y, o = {}) {
  let cx = 0, cy = 0, r = 0, slow = 1e9; for (const u of L) { cx += u.x / L.length; cy += u.y / L.length; r = Math.max(r, room(u)); slow = Math.min(slow, W.P[u.p].st[u.t].spd); } let dx = +o.dx || 0, dy = +o.dy || 0, q = Math.sqrt(dx * dx + dy * dy); const set = q > 1e-6, d = dist(x, y, cx, cy); if (!set) { dx = x - cx; dy = y - cy; q = d; if (d < .5) { dx = 0; dy = 1; q = 1; } } dx /= q; dy /= q;
  const M = W.N * C - EDGE, gap = r * 2 * FLUG.gap + .3, n = L.length, k = Math.max(1, Math.min(n, (+o.w | 0) || Math.ceil(Math.sqrt(n * 2.2)))), S = L.slice().sort((a, b) => (UNITS[a.t].hold ? 1 : 0) - (UNITS[b.t].hold ? 1 : 0) || a.id - b.id), P = []; for (let i = 0; i < n; i += k) { const R = S.slice(i, i + k).map(u => [(u.x - cx) * -dy + (u.y - cy) * dx, u]).sort((a, b) => a[0] - b[0] || a[1].id - b[1].id); R.forEach(([, u], j) => { const s = (j - (R.length - 1) / 2) * gap, b = (i / k) * gap + Math.abs(s) * .45; P.push([u, s, b]); }); }
  const m = P.reduce((a, p) => a + p[2], 0) / n; return P.map(([u, s, b]) => [u, clamp(x - dx * (b - m) - dy * s, EDGE, M), clamp(y - dy * (b - m) + dx * s, EDGE, M), n > 1 || set ? dx : undefined, n > 1 || set ? dy : undefined, d > 6 && n > 1 ? slow : 0, 0, 0]);
}
export function group(W, L, x, y, k, queue, o) { for (const [u, X, Y, fx, fy, cap] of layout(W, L, x, y, o)) { const q = { k: k === 'watch' ? 'amove' : k, x: X, y: Y, px: u.x, py: u.y, cap: k === 'patrol' ? 0 : cap }; if (fx != null) { q.fx = fx; q.fy = fy; } W._order(u, q, queue); } }
export function born(W, u, b) { u.al = 0; u.hx = u.x; u.hy = u.y; const r = b.h * C / 2 + 4, x = b.rx ?? b.cx, y = b.ry ?? b.cy + r, a = u.id * 2.4, k = b.rx != null ? 1.6 : .8; W._order(u, { k: 'amove', x: x + cos(a) * k * (1 + u.id % 3), y: y + sin(a) * k * (1 + u.id % 3) }); }
// ---------- Ein Takt eines Fliegers ----------
export function unit(W, u) {
  const p = W.P[u.p], s = p.st[u.t], d = kit(u.t, p.f), A = d.air; if (u.tox > W.t) { if (!p.ch?.god) u.hp -= u.toxv * DT; if (u.hp <= 0) return W._die(u, u.toxb); } if (u.cd > 0) u.cd -= DT; u.act = 0; u.sp = 1; u.hs = u.ban > W.t ? 1.15 : 1; const o = u.o, v = speed(W, u, s), spd = o?.cap ? Math.min(o.cap, v) : v; const R = rough(W) * (A.wind || 0); if (R && u.al > .5) { const [gx, gy] = gust(W); drift(W, u, gx * R * .055, gy * R * .055); }
  if (!o || o.k !== 'pick' && o.k !== 'unload') lift(u, 1); if (u.ov) { if (W.t >= u.ov[2] || (o && o.k !== 'atk' && o.k !== 'amove' && o.k !== 'patrol') || steer(W, u, u.ov[0], u.ov[1], 1, v)) u.ov = undefined; else return; }
  if (!o) { if (!d.atk) return rest(W, u, v); const far = u.st === 0 ? 17 : u.st === 1 ? 9 : 2, e = prey(W, u, s, d, (u.st === 2 ? reach(s, d) : Math.max(reach(s, d) + 3, u.st ? 7 : 11))); if (e && dist(u.x, u.y, u.hx, u.hy) < far + 6 && strike(W, u, e, s, d, v, u.st !== 2)) return; return rest(W, u, v); }
  switch (o.k) {
    case 'move': if (steer(W, u, o.x, o.y, .35 + R * .8, spd)) W._halt(u, o); return;
    case 'amove': case 'patrol': { if (d.atk) { const e = prey(W, u, s, d, Math.max(reach(s, d) + 3, 11)); if (e && strike(W, u, e, s, d, v, true)) return; } if (steer(W, u, o.x, o.y, .5 + R * .8, spd)) { if (o.k === 'patrol') { [o.x, o.y, o.px, o.py] = [o.px, o.py, o.x, o.y]; } else W._halt(u, o); } return; }
    case 'atk': { const e = W.id.get(o.id); if (!e || e.dead || e.in || !kan(W, u, e) || (e.k === 'u' && !visible(W, u.p, e))) { const n = o.hard && !u.q.length && prey(W, u, s, d, 14, o.rz); if (n) { o.id = n.id; return; } return W._next(u); } strike(W, u, e, s, d, v, true); return; }
    case 'pick': return pick(W, u, o, spd); case 'unload': return unload(W, u, o, spd); case 'roam': return roam(W, u, o, spd);
  } W._next(u);
}
const reach = (s, d) => (d.air.att === 'bomb' ? 1 : s.rng);
// Ohne Auftrag: auf dem Platz schweben, wer abgetrieben ist, kommt zurück
function rest(W, u, v) { const D = dist(u.x, u.y, u.hx, u.hy); if (D > (u.wm ? .5 : 2)) { u.wm = 1; steer(W, u, u.hx, u.hy, .4, v * .8); } else { u.wm = 0; u.ve = 0; if (u.fx != null) rot(u, u.fx, u.fy, UNITS[u.t].air.turn * DT * .5); } }
// ---------- Angriff aus der Luft ----------
// Ziel: Flieger (nur wer sie trifft), Truppen, Gebäude. Bomben und Feuer suchen dichte Haufen und Bauten, Schüsse den Nächsten
export function prey(W, u, s, d, r, rz) {
  let e = u.tgt && W.id.get(u.tgt); if (e && (e.dead || e.in || !kan(W, u, e) || (e.k === 'u' ? !visible(W, u.p, e) || dist(u.x, u.y, e.x, e.y) > r + 4 : false))) e = null; if (e && (W.t + u.id) % 10) return e; if (!e && (W.t + u.id) % 4) return null;
  const T = W.P[u.p].team, at = d.air.att, wide = at !== 'shot', v = W.vis[u.p], N = W.N; let b = null, bs = 1e9; if (at !== 'bomb') for (const a of W.AU) { if (a.dead || a.in || a === u || !W.war(T, W.P[a.p].team) || !visible(W, u.p, a)) continue; const q = dist(u.x, u.y, a.x, a.y); if (q < r && q - 3 < bs) { bs = q - 3; b = a; } }
  W.near(u.x, u.y, r, (a, D) => { if (a.calm || !W.war(T, W.P[a.p].team) || v[W.pf.cell(a.x, a.y)] !== 2) return; let k = Math.sqrt(D) + (UNITS[a.t].atk && a.t !== 'worker' ? 0 : 2) - (aa(kit(a.t, W.P[a.p].f)) > 1 ? 2 : 0); if (wide) { let n = 0; W.near(a.x, a.y, 1.8, w => { if (n < 6 && W.war(T, W.P[w.p].team)) n++; }); k -= n * .9; if (at === 'bomb' && a.mvd >= W.t - 2) k += 3; } for (const x in d.bonus) if (UNITS[a.t].tags.includes(x)) k -= 1.5; if (k < bs) { bs = k; b = a; } });
  if (at !== 'shot' || !b) for (const a of W.B) { if (a.dead || a.p < 0 || !W.war(T, W.P[a.p].team) || BUILDINGS[a.t].trap || a.t === 'bridge' || !v[a.y * N + a.x]) continue; const q = Math.max(0, dist(u.x, u.y, a.cx, a.cy) - a.w * C / 2); if (q > r) continue; const B = BUILDINGS[a.t], k = q + (B.wall || B.spiky ? 9 : B.flat ? 6 : B.arrows || B.gun ? -1 : 1) - (rz ? 6 : 0); if (k < bs) { bs = k; b = a; } }
  if (e && b && b !== e) { const q = e.k === 'b' ? dist(u.x, u.y, e.cx, e.cy) : dist(u.x, u.y, e.x, e.y), w = b.k === 'b' ? dist(u.x, u.y, b.cx, b.cy) : dist(u.x, u.y, b.x, b.y); if (w + 2 > q) b = e; } u.tgt = b ? b.id : 0; return b;
}
export function strike(W, u, e, s, d, v, chase) {
  const A = d.air, R = e.k === 'b', X = R ? clamp(u.x, e.x * C + .6, (e.x + e.w) * C - .6) : e.x, Y = R ? clamp(u.y, e.y * C + .6, (e.y + e.h) * C - .6) : e.y, q = dist(u.x, u.y, X, Y), bomb = A.att === 'bomb', rng = bomb ? .8 : s.rng, near = q <= rng, gx = R && bomb ? (X + e.cx) / 2 : X, gy = R && bomb ? (Y + e.cy) / 2 : Y;
  if (u.al < .8) return true; if (!near) { if (!chase) return false; steer(W, u, gx, gy, bomb ? .3 : rng * .9, v); } else if (bomb && !A.over) steer(W, u, gx, gy, .3, v * .6); else { u.ve = Math.max(0, (u.ve || 0) - v * .1); face(u, X, Y); }
  u.act = near ? 2 : 0; if (!near || u.cd > 0) return true; const D = q || 1, cs = q < .6 ? 1 : (u.vx * (X - u.x) + u.vy * (Y - u.y)) / D; if (!bomb && cs < .9) return true;
  u.cd = s.cd / u.hs * (d.pow && W._damp(u.x, u.y) ? 1.3 : 1); const k = (u.vet ? 1.12 : 1) * (u.cry > W.t ? 1.25 : 1), at = { atk: s.atk * k, k: s.k * k, h: null, x: u.x, y: u.y }; W.ev.push(['hit', u.id, e.id]);
  if (bomb) drop(W, u, d, at, X, Y, e); else if (A.att === 'fire') flame(W, u, d, at, e, X, Y); else W._shoot(u, d, e, at, R ? e.cx : e.x, R ? e.cy : e.y, q, R ? rect(e) : null);
  if (A.over) { const M = W.N * C - EDGE; u.ov = [clamp(X + u.vx * A.over, EDGE, M), clamp(Y + u.vy * A.over, EDGE, M), W.t + 50]; } return true;
}
// Bomben fallen senkrecht mit etwas Schwung, Wind streut sie. vol = mehrere hintereinander in Flugrichtung. Geschosse mit fl = Fall aus dieser Höhe (Bild)
function drop(W, u, d, at, X, Y, e) { const A = d.air, n = d.vol || 1, T = Math.round(3 + Math.sqrt(A.h) * 3.4), w = .35 + rough(W) * (A.wind || 0) * 1.4; for (let i = 0; i < n; i++) { const o = (i - (n - 1) / 2) * (d.area || 1) * .9, x = X + u.vx * o + (hash(u.id, W.t, i) - .5) * w * 2, y = Y + u.vy * o + (hash(u.id, W.t, i + 50) - .5) * w * 2; W.shots.push({ id: W.nid++, a: u.t, p: u.p, x: u.x, y: u.y, X: x, Y: y, e: 0, b: 0, tb: e.k === 'b' ? e.id : 0, t: W.t + i * 2, T: W.t + T + i * 2, atk: at.atk, k: at.k, sc: 1, h: null, fl: A.h }); } W.ev.push(['bomb', u.id, u.x, u.y]); }
// Feuerstrahl: burst Stöße wandern vom Rand vor dem Ziel über es hinweg. Gegen Flieger gehen alle auf das Ziel
function flame(W, u, d, at, e, X, Y) { const A = d.air, n = A.burst || 5, L = 2.2 + (d.area || 1); for (let i = 0; i < n; i++) { const o = (i / Math.max(1, n - 1) - .35) * L, a = e.air ? 0 : 1; W.shots.push({ id: W.nid++, a: u.t, p: u.p, x: u.x, y: u.y, X: X + u.vx * o * a, Y: Y + u.vy * o * a, e: e.air ? e.id : 0, b: 0, tb: e.k === 'b' ? e.id : 0, t: W.t + i * 2, T: W.t + 4 + i * 2, atk: at.atk, k: at.k, sc: 2.2 / n, h: null, fi: 1 }); } W.ev.push(['flame', u.id, X, Y, n * 2 + 4, e.air ? e.id : 0]); }
// ---------- Einladen und ausladen ----------
// Landeplatz: freie Zelle nahe (x, y), rundum begehbar, kein Wasser, kein Gebäude. null = keiner
export function spot(W, T, x, y, r = 14) { const N = W.N, cx = clamp(Math.floor(x / C), 1, N - 2), cy = clamp(Math.floor(y / C), 1, N - 2); let b = -1, bd = 1e9; for (let q = 0; q <= r && q * q <= bd; q++) for (let j = -q; j <= q; j++) for (let i = -q; i <= q; i += j === -q || j === q ? 1 : 2 * q || 1) { const X = cx + i, Y = cy + j, D = i * i + j * j; if (D >= bd || X < 2 || Y < 2 || X > N - 3 || Y > N - 3) continue; let ok = true; for (let k = 0; k < 9 && ok; k++) { const c = (Y + ((k / 3) | 0) - 1) * N + X + k % 3 - 1; ok = W.pf.pass(c, T) && !W.shut?.[c] && (!W.occ[c] || !!BUILDINGS[W.id.get(W.occ[c])?.t]?.flat); } if (ok) { bd = D; b = Y * N + X; } } return b < 0 ? null : [(b % N + .5) * C, (((b / N) | 0) + .5) * C]; }
const ready = (W, u, o, spd) => { if (o.lx == null || o.rv !== W.rv) { o.rv = W.rv; const g = spot(W, W.team(u.p), o.x, o.y, o.k === 'pick' ? 8 : 18); if (!g) { W.ev.push(['noland', u.p]); W._next(u); return false; } [o.lx, o.ly] = g; } const d = dist(u.x, u.y, o.lx, o.ly); if (!steer(W, u, o.lx, o.ly, .5, spd) && d > .9) { lift(u, d < 3 ? .5 : 1); return false; } lift(u, 0); return u.al <= .05; };
function pick(W, u, o, spd) { o.t ??= W.t; const down = ready(W, u, o, spd); if (u.o !== o) return; if (down && (W.t + u.id) % 5 === 0 && !W.U.some(v => !v.dead && !v.in && v.o?.k === 'board' && v.o.id === u.id) || W.t - o.t > FLUG.load) W._next(u); }
const fitsIn = (u, v) => { const T = UNITS[v.t].tags; return !v.air && (T.includes('inf') || (UNITS[u.t].air.cav && T.includes('cav'))); };
// Befehl „einsteigen“ in den Flieger b: verteilt nach Platz, der Flieger landet beim nächsten Mann
export function enter(W, pi, b, L, queue) { let k = 0, n = W.cargo(b), f = null; const hold = UNITS[b.t].hold; for (const u of W.U) if (u.o?.k === 'board' && u.o.id === b.id && !u.dead && !L.includes(u)) n += W.bulk(u); for (const u of L) if (fitsIn(b, u) && n + W.bulk(u) <= hold) { n += W.bulk(u); W._order(u, { k: 'board', id: b.id }, queue); if (!f || dist(u.x, u.y, b.x, b.y) < dist(f.x, f.y, b.x, b.y)) f = u; k++; } if (k && (b.o?.k !== 'pick') && b.p === pi) W._order(b, { k: 'pick', x: f.x, y: f.y }); return k; }
// Ein Mann auf dem Weg an Bord
export function board(W, u, o, b, spd) { if (!b || b.dead || W.cargo(b) + W.bulk(u) > UNITS[b.t].hold) return W._next(u); const q = b.o?.k === 'pick' ? b.o : null; if (!q) { o.w = (o.w || 0) + 1; if (o.w > 30) return W._next(u); } else o.w = 0; if (b.al < .15 && dist(u.x, u.y, b.x, b.y) < 2.3) { b.inn.push(u.id); u.in = b.id; u.o = null; u.q = []; u.act = 0; u.mv = null; W.ev.push(['board', u.id, b.id]); return; } const x = q?.lx ?? b.x, y = q?.ly ?? b.y, g = W.reachable(u, x, y); if (W.go(u, g[0], g[1], 1.2, null, spd) && dist(u.x, u.y, x, y) > 4) W._next(u); }
function unload(W, u, o, spd) {
  if (!u.inn?.length && !o.out) return W._next(u); if (W.w2b && jump(W, u, o, spd)) return; if (!ready(W, u, o, spd)) return; o.out ||= []; if ((W.t + u.id) % 2 === 0 && u.inn.length) { const i = u.inn.shift(), v = W.id.get(i); if (v) { const a = o.out.length * 2.4, r = 1.1 + (o.out.length % 3) * .45; put(W, v, u.x + cos(a) * r, u.y + sin(a) * r); o.out.push(i); W.ev.push(['board', v.id, u.id]); } }
  if (!u.inn.length) { const L = o.out.map(i => W.id.get(i)).filter(v => v && !v.dead && !v.in && !v.o); o.out = null; if (L.length) W._group(L, ...W.reachable(L[0], o.x, o.y), 'amove', false, 0, {}); W._next(u); }
}
export function put(W, v, x, y) { const T = W.pt(v), N = W.N; if (!W.pf.pass(W.pf.cell(x, y), T)) { const c = W.pf.near(Math.floor(x / C), Math.floor(y / C), T); if (c >= 0) { x = (c % N + .5) * C; y = (((c / N) | 0) + .5) * C; } } v.in = 0; v.x = x; v.y = y; v.hx = x; v.hy = y; v.o = null; v.q = []; v.mv = null; }
// Selbst erkunden: nächste unbekannte Gegend. Ist alles gesehen, endet der Befehl
function roam(W, u, o, spd) { const N = W.N, v = W.vis[u.p]; if (o.x == null) { let b = -1, bd = 1e9; for (let k = 0; k < 40; k++) { const X = 3 + Math.floor(rnd(W) * (N - 6)), Y = 3 + Math.floor(rnd(W) * (N - 6)), c = Y * N + X; if (v[c]) continue; const D = dist((X + .5) * C, (Y + .5) * C, u.x, u.y); if (D < bd) { bd = D; b = c; } } if (b < 0) { if ((o.no = (o.no || 0) + 1) > 6) { W.ev.push(['roamed', u.p, u.id]); W._next(u); } return; } o.no = 0; o.x = (b % N + .5) * C; o.y = (((b / N) | 0) + .5) * C; } if (steer(W, u, o.x, o.y, 1, spd) || ((W.t + u.id) % 10 === 0 && v[W.pf.cell(o.x, o.y)])) o.x = null; }
// ---------- Absturz ----------
// Er stürzt mit etwas Schwung und schlägt dort auf: Feinde darunter bekommen den Schaden (Geschoss mit cr). Wer an Bord war, fällt mit: über Land kostet das je nach Höhe bis zu 60 % seines Lebens, Angeschlagene überleben es nicht.
// Über tiefem Wasser, Fels und Lava ist niemand zu retten; wer auf einem Haus aufschlägt, landet daneben
export function crash(W, u, by) {
  const A = UNITS[u.t].air, M = W.N * C - EDGE, T = 4 + Math.round(9 * u.al), x = clamp(u.x + u.vx * (u.ve || 0) * T * DT * .6, EDGE, M), y = clamp(u.y + u.vy * (u.ve || 0) * T * DT * .6, EDGE, M), c = W.pf.cell(x, y), land = (W.ter[c] !== 1 && W.ter[c] !== 3 || !!W.deck[c]) && !W.shut?.[c]; let ok = 0, gone = 0;
  W.ev.push(['crash', u.id, u.t, u.p, u.x, u.y, x, y, T, u.al, W.ter[c] === 1 && !W.deck[c] ? 1 : 0]); if (A.wreck && u.al > .3) W.shots.push({ id: W.nid++, a: u.t, p: u.p, x: u.x, y: u.y, X: x, Y: y, e: 0, b: 0, tb: 0, t: W.t, T: W.t + T, atk: A.wreck[1], k: 1, sc: 1, h: null, cr: 1 });
  if (u.inn) { const L = u.inn; u.inn = []; L.forEach((i, n) => { const v = W.id.get(i); if (!v) return; put(W, v, x + cos(n * 2.4) * (.8 + n % 3 * .4), y + sin(n * 2.4) * (.8 + n % 3 * .4)); if (!land) { v.x = x; v.y = y; W._die(v, by, 2); gone++; return; } if (bail(W, v, u.al)) { ok++; return; } v.slow = W.t + 40; W._harm(v, W.P[v.p].st[v.t].hp * FLUG.fall * u.al, by); if (v.dead) gone++; else ok++; }); if (ok + gone) W.ev.push(['abgang', u.p, ok, gone, x, y]); }
}
export const wreck = s => ({ ...WRACK, area: UNITS[s.a].air.wreck?.[0] || WRACK.area });
// ---------- Wetter und Heilung ----------
export function bolt(W, x, y) { for (const u of W.AU) if (!u.dead && !u.in && dist(u.x, u.y, x, y) < 3) W._harm(u, 90); }
// Einmal je Sekunde: am eigenen Haus erholen sie sich
export function second(W) { if (!W.AU.length) return; for (const u of W.AU) { if (u.dead || u.in || u.p === 'w') continue; const m = W.P[u.p].st[u.t].hp; if (u.hp >= m || W.t - (u.ht || -999) < FLUG.nest[2]) continue; if (nest(W, u, FLUG.nest[1])) u.hp = Math.min(m, u.hp + m * FLUG.nest[0]); } }
export function nest(W, u, r = 1e9) { let b = null; for (const q of W.B) { if (q.dead || !q.done || !W.ally(u.p, q.p) || !(q.t === 'hall' || q.t === 'castle' || q.t === 'uniq')) continue; const d = dist(u.x, u.y, q.cx, q.cy) - q.w * C / 2; if (d < r) { r = d; b = q; } } return b; }
export function sum(W, m) { for (const u of W.U) if (u.air) { m(u.al); m(u.ve || 0); m(u.vx); m(u.vy); if (u.ov) { m(u.ov[0]); m(u.ov[2]); } m((u.inn?.length || 0) + 7); } }
