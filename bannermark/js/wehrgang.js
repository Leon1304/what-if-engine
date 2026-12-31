// Wehrgang: Treppen, Wege oben auf der Steinmauer, Sturmleitern, Kampf auf der Mauerkrone, Tor von innen öffnen. Läuft im Gleichschritt auf allen Rechnern (kein Math.random, sin, cos, hypot).
// Wer oben ist, steht nicht an einem freien Punkt, sondern auf einem Mauerstück: u.on = Stück, u.td = Richtung der Nachbarzelle (0 O, 1 S, 2 W, 3 N), u.tf = 0 (Mitte des Stücks) bis .5 (Rand). Das Bild setzt das auf die gebogene Mauer um (walls.js top).
// u.tp = was er dort tut: 0 oben, 1 Treppe hinauf, 2 Treppe hinunter, 3 Sturmleiter hinauf, 4 ohne Treppe hinauf, 5 ohne Treppe (oder über die Leiter) hinunter. u.tk = Stand 0 (unten) bis 1 (oben), u.wx/wy = Fußpunkt.
// u.ps/u.sl = sein Posten (Stück und Platz), u.tl = Spur im Gedränge (0 außen, 1 innen).
// Sturmleiter in W.LD: { id, p, b: Mauerstück, d: Seite, x, y: Fuß, ph: 0 getragen, 1 wird aufgerichtet, 2 steht, 3 umgestoßen, k: Fortschritt, w: Druck der Verteidiger, n: wie oft gefallen, t: seit wann, u: zuletzt gebraucht, df: Schützen, die sie abwehren }
import { C, UNITS, BUILDINGS, hero } from './data.js'; import { dist, clamp } from './num.js'; import { kit } from './nation.js'; import { gateEnds, onGate } from './sim.js';
export const LADDER = [0, 20, 0, 0], STURM = { men: 5, max: 6, up: 2.4, rise: 1.8, push: 2.6, fall: 24, soft: 1.35, gate: 2.5, seat: 4, help: 5, stone: 8, rock: 5, weak: .2, cover: .5 };      // men = Mann je Leiter, up = Sekunden hinauf, rise = aufrichten, push = Sekunden zum Umstoßen, fall = Sturzschaden, soft = Treffer auf der Leiter, gate = Sekunden bis das Tor von innen offen ist, help = so weit laufen Schützen oben zu einer Leiter, stone = Takte zwischen zwei Steinwürfen je Schütze, rock = Schaden eines Steins, weak = so viel schiebt ein Schütze gegen einen Nahkämpfer
const D4 = [[1, 0], [0, 1], [-1, 0], [0, -1]], R8 = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]], FAR = 1e6, FOOT = 1.2;
const isWall = b => !!b && b.k === 'b' && !b.dead && !!BUILDINGS[b.t].wall, stone = b => !!b && b.t === 'walls' && b.done && !b.dead;
export const touch = (W, b) => { const d = BUILDINGS[b.t]; W.wgd = Math.max(W.wgd | 0, d.wall || b.t === 'hall' ? 2 : d.flat || d.trap ? 0 : 1); };
export const climber = u => { const d = UNITS[u.t], T = d.tags; return T.includes('inf') && !d.boom && d.atk > 0 && u.t !== 'worker'; };
// Höhenband einer Figur: 0 Boden, 1 oben. Nahkampf nur, wenn sich die Bänder berühren
const lev = u => (!u.on ? 0 : u.tp ? u.tk : 1);
export const meets = (u, e) => (e.k !== 'u' ? !u.on : Math.abs(lev(u) - lev(e)) <= .36);
export const exposed = e => (e.on && e.tp > 2 ? STURM.soft : 1);
// Wer am Fuß seiner Leiter wartet, steht im toten Winkel und hält den Schild über den Kopf: Pfeile von oben treffen ihn schwächer
export const covered = (W, e) => { const l = W.LD.find(q => q.id === e.o.l); return l && l.ph && dist(e.x, e.y, l.x, l.y) < 3.4 ? STURM.cover : 1; };

// ---------- Plan der Mauern: Züge, Innenseite, Treppen. Rechnet nur aus dem Zustand der Welt ----------
// Wege vom Haus des Besitzers, Mauern und Tore sperren: was er ohne Tor erreicht, ist innen
function field(W, p) {
  const N = W.N, F = new Float32Array(N * N).fill(FAR), Q = new Int32Array(N * N), { ter, occ } = W, H = W.B.filter(b => b.p === p && b.t === 'hall' && !b.dead), P = W.P[p], S = H.length ? H.map(b => [b.x + (b.w >> 1), b.y + (b.h >> 1)]) : [[Math.floor(P?.base?.[0] ?? N / 2), Math.floor(P?.base?.[1] ?? N / 2)]];
  let n = 0; for (const [x, y] of S) { const c = y * N + x; if (F[c] === FAR) { F[c] = 0; Q[n++] = c; } } for (let h = 0; h < n; h++) { const c = Q[h], x = c % N, v = F[c] + 1; for (let d = 0; d < 4; d++) { const k = d === 0 ? (x < N - 1 ? c + 1 : -1) : d === 1 ? c + N : d === 2 ? (x ? c - 1 : -1) : c - N; if (k < 0 || k >= N * N || F[k] !== FAR || ter[k] === 3) continue; const o = occ[k]; if (o && isWall(W.id.get(o))) continue; F[k] = v + (ter[k] ? 3 : 0); Q[n++] = k; } }
  const [hx, hy] = S[0]; for (let c = 0; c < N * N; c++) if (F[c] === FAR) { const x = c % N - hx, y = ((c / N) | 0) - hy; F[c] = FAR + Math.sqrt(x * x + y * y); } return F;
}
export function wehr(W) {
  if (W.wg && !W.wgd) return W.wg; const N = W.N, old = W.wg, FF = old && W.wgd < 2 ? old.F : new Map(), G = { n: new Map(), F: FF, sec: [], way: new Map() }; W.wgd = 0; W.wg = G; const L = W.B.filter(b => b.t === 'walls' && !b.dead); if (!L.length) return G;
  const at = (x, y) => (x < 0 || y < 0 || x >= N || y >= N ? null : W.id.get(W.occ[y * N + x])), F = p => { let f = FF.get(p); if (!f) FF.set(p, f = field(W, p)); return f; };
  // l = Mauer oder Tor in dieser Richtung (1 Mauer, 2 Tor), sg = +1, wenn innen rechts liegt, sobald man in diese Richtung geht
  for (const b of L) { const l = [0, 0, 0, 0]; D4.forEach(([i, j], d) => { const q = at(b.x + i, b.y + j); if (!isWall(q)) return; if (!BUILDINGS[q.t].gate) l[d] = 1; else if (q.dg ? gateEnds(q).some(e => e[4] === b.x && e[5] === b.y) : (q.r % 2 === 0) === (j === 0)) l[d] = 2; }); G.n.set(b.id, { b, l, o: [0, 1, 2, 3].filter(d => l[d]), sg: [0, 0, 0, 0], st: null, sec: -1 }); }
  const near = (n, d) => { const q = at(n.b.x + D4[d][0], n.b.y + D4[d][1]); return q ? G.n.get(q.id) : null; };
  // Stimme eines Stücks beim Durchgehen von a nach e: +1 innen rechts, −1 innen links
  const vote = (n, a, e) => { const f = F(n.b.p), s = (from, to) => { let m = 9e9; for (let k = from + 1; k % 8 !== to % 8 && k < from + 8; k++) { const [i, j] = R8[k % 8], x = n.b.x + i, y = n.b.y + j; if (x < 0 || y < 0 || x >= N || y >= N || W.ter[y * N + x] === 3 || isWall(at(x, y))) continue; m = Math.min(m, f[y * N + x]); } return m; }, r = s(e * 2, a * 2), l = s(a * 2, e * 2); return (r === l ? 0 : r < l ? 1 : -1) * (n.b.fl ? -1 : 1); };
  const seen = new Set(); for (const b of L) {
    const n0 = G.n.get(b.id); if (seen.has(n0) || n0.o.length > 2) continue; const chain = [], run = (n, d, back) => { let e = d; for (let i = 0; i < 900; i++) { const m = near(n, e); if (!m || seen.has(m) || m.o.length > 2 || !m.l[(e + 2) % 4]) return; const a = (e + 2) % 4, x = m.o.find(q => q !== a); seen.add(m); if (back) chain.unshift([m, x ?? (a + 2) % 4, a]); else chain.push([m, a, x ?? (a + 2) % 4]); if (x == null) return; n = m; e = x; } };
    seen.add(n0); const [p, q] = n0.o.length > 1 ? n0.o : n0.o.length ? [n0.o[0], (n0.o[0] + 2) % 4] : [2, 0]; chain.push([n0, p, q]); if (n0.l[q]) run(n0, q, 0); if (n0.l[p]) run(n0, p, 1); let s = 0; for (const [n, a, e] of chain) s += vote(n, a, e); s = s < 0 ? -1 : 1; for (const [n, a, e] of chain) { n.sg[e] = s; n.sg[a] = -s; }
  }
  // Abzweig: der durchlaufende Teil hat seine Außenseite dort, wo es weiter nach Hause ist
  for (const b of L) { const n = G.n.get(b.id); if (n.o.length < 3) continue; for (const d of [0, 1]) if (n.l[d] && n.l[d + 2]) { const s = vote(n, d + 2, d) || 1; n.sg[d] = s; n.sg[d + 2] = -s; } }
  // zusammenhängende Wehrgänge (nur fertige Steinmauern)
  for (const b of L) { const n = G.n.get(b.id); if (!b.done || n.sec >= 0) continue; const Q = [n], i = G.sec.length; n.sec = i; for (let h = 0; h < Q.length; h++) for (const d of Q[h].o) { const m = near(Q[h], d); if (m && m.b.done && m.sec < 0) { m.sec = i; Q.push(m); } } G.sec.push({ L: Q, st: [] }); }
  // Treppen: in der Nähe jedes Tores, sonst alle acht Felder, mindestens eine je Wehrgang
  const free = (x, y) => { if (x < 1 || y < 1 || x > N - 2 || y > N - 2) return false; const c = y * N + x, q = W.occ[c] && W.id.get(W.occ[c]); return W.ter[c] === 0 && !(W.res[c] && W.res[c] !== 5) && (!q || !!BUILDINGS[q.t].flat); };
  const place = n => { if (n.o.length > 2 || !n.o.length) return null; const e = n.o[n.o.length - 1], a = n.o.length > 1 ? n.o[0] : (e + 2) % 4; for (const d of [0, 1, 2, 3]) { if (n.l[d] || d === a || d === e) continue; let k = 0; for (let q = e * 2 + 1; q % 8 !== a * 2; q++) if (q % 8 === d * 2) k = 1; if ((k ? 1 : -1) !== n.sg[e]) continue; if (free(n.b.x + D4[d][0], n.b.y + D4[d][1])) return d; } return null; };
  for (const S of G.sec) { const can = new Map(), got = new Set(), reach = (n, r, ok) => { const D = new Map([[n, 0]]), Q = [n]; for (let h = 0; h < Q.length; h++) { const m = Q[h], v = D.get(m); if (ok(m, v)) return m; if (v >= r) continue; for (const d of m.o) { const q = near(m, d); if (q && q.sec === n.sec && !D.has(q)) { D.set(q, v + 1); Q.push(q); } } } return null; }; for (const n of S.L) { const d = place(n); if (d != null) can.set(n, d); }
    const put = n => { got.add(n); n.st = { d: can.get(n), x: n.b.cx + D4[can.get(n)][0] * FOOT, y: n.b.cy + D4[can.get(n)][1] * FOOT }; S.st.push(n); }, clear = (n, r) => !reach(n, r, m => got.has(m));
    for (const n of S.L) if (n.l.includes(2) && clear(n, 4)) { const m = reach(n, 5, (m, v) => v > 0 && m.o.length === 2 && can.has(m)) || reach(n, 5, m => can.has(m)); if (m && !got.has(m)) put(m); }
    for (const n of S.L) if (can.has(n) && n.o.length === 2 && (n.b.x + n.b.y * 3) % 8 === 3 && !got.has(n) && clear(n, 4)) put(n);
    if (!S.st.length && can.size) { const K = [...can.keys()], m = K.filter(n => n.o.length === 2); put((m.length ? m : K)[(m.length || K.length) >> 1]); } } return G;
}
export const nodeOf = (W, id) => wehr(W).n.get(id);
const step = (W, n, d) => { const q = W.id.get(W.occ[(n.b.y + D4[d][1]) * W.N + n.b.x + D4[d][0]]); return q ? wehr(W).n.get(q.id) : null; };
// Schritte bis zum Stück g, von jedem Stück desselben Wehrgangs aus
function ways(W, g) { const G = wehr(W); let D = G.way.get(g); if (D) return D; D = new Map([[g, 0]]); const Q = [G.n.get(g)]; if (!Q[0]) return D; for (let h = 0; h < Q.length; h++) for (const d of Q[h].o) { const m = step(W, Q[h], d); if (m && m.sec === Q[0].sec && !D.has(m.b.id)) { D.set(m.b.id, D.get(Q[h].b.id) + 1); Q.push(m); } } if (G.way.size > 60) G.way.clear(); G.way.set(g, D); return D; }
// Plätze eines Stücks [Richtung, Abstand, Nahkämpfer]: zwei für Schützen wie bisher, dazu zwei für Nahkämpfer dazwischen
export function slots(n) { const [a, b] = n.o; if (a == null) return []; return b == null ? [[a, .2, 0], [a, .44, 0], [a, .32, 1]] : [[a, .24, 0], [b, .24, 0], [b, .02, 1], [b, .48, 1]]; }
const set = (W, u) => { const b = W.id.get(u.on), q = D4[u.td | 0], f = (u.tf || 0) * C; if (b) { u.x = b.cx + q[0] * f; u.y = b.cy + q[1] * f; } };
function taken(W, id, i, me) { for (const v of W.U) { if (v === me || v.dead) continue; const o = v.o; if (o?.k === 'man' ? o.id === id && o.sl === i : v.ps === id && v.sl === i && v.on) return true; } return false; }
export function seat(W, id, u) { const n = nodeOf(W, id); if (!n) return -1; const m = UNITS[u.t].rng ? 0 : 1, S = slots(n); for (let i = 0; i < S.length; i++) if (S[i][2] === m && !taken(W, id, i, u)) return i; return -1; }
// Befehl „Mauer besetzen“: verteilt die Leute vom gewählten Stück aus nach beiden Seiten
export function man(W, pi, b, L, queue) {
  const n0 = nodeOf(W, b.id); if (!n0) return 0; const ally = W.ally(pi, b.p); L = L.filter(u => climber(u) && (ally ? u.on || W.touches(u, [b.x, b.y, b.x, b.y]) : u.on && nodeOf(W, u.on)?.sec === n0.sec)); if (!L.length) return -1; const use = new Set(), key = (a, i) => a * 8 + i; for (const v of W.U) { if (v.dead || L.includes(v)) continue; const o = v.o; if (o?.k === 'man' && o.sl != null) use.add(key(o.id, o.sl)); else if (v.on && v.ps) use.add(key(v.ps, v.sl)); }
  let k = 0; for (const m of [0, 1]) { const R = L.filter(u => (UNITS[u.t].rng ? 0 : 1) === m), Q = [n0], see = new Set(Q); let j = 0; for (let h = 0; h < Q.length && j < R.length; h++) { const n = Q[h]; if (n.b.done && W.ally(pi, n.b.p) === ally) slots(n).forEach((s, i) => { if (s[2] === m && j < R.length && !use.has(key(n.b.id, i))) { W._order(R[j++], { k: 'man', id: n.b.id, sl: i }, queue); k++; } }); for (const d of n.o) { const q = step(W, n, d); if (q && q.sec === n0.sec && !see.has(q)) { see.add(q); Q.push(q); } } } } return k;
}
// ---------- Eine Figur auf der Mauer ----------
const start = (u, on, tp, x, y) => { u.on = on; u.tp = tp; u.wx = x; u.wy = y; u.mv = null; u.td = 0; u.tf = 0; u.tgt = 0; u.act = 0; u.run = 0; };
const land = (W, u) => { u.on = 0; u.tp = 0; u.tk = 0; u.ps = 0; u.li = 0; u.x = u.wx; u.y = u.wy; u.hx = u.x; u.hy = u.y; u.mv = null; };
// Steigen: Lage zwischen Fußpunkt und Mauermitte. Wer dicht über oder unter sich jemanden hat, wartet
function climb(W, u, dir, sec, spd) {
  const b = W.id.get(u.on); let stop = 0; W.near(u.x, u.y, 1.6, v => { if (v === u || v.on !== u.on || !v.tp || v.li !== u.li) return; const up = v.tp === 1 || v.tp > 2 && v.tp < 5; if (up === (dir > 0) && (v.tk - u.tk) * dir > 0 && Math.abs(v.tk - u.tk) < .3) stop = 1; if (u.tp === 3 && up && v.tk === u.tk && v.id < u.id) stop = 1; });
  if (!stop) { u.tk = clamp(u.tk + dir * DT(u, sec, spd), 0, 1); u.mvd = W.t; } u.x = u.wx + (b.cx - u.wx) * u.tk; u.y = u.wy + (b.cy - u.wy) * u.tk; u.vx = (b.cx - u.wx) * dir; u.vy = (b.cy - u.wy) * dir; if (u.tp > 2) { u.vx *= dir; u.vy *= dir; } return dir > 0 ? u.tk >= 1 : u.tk <= 0;
}
const DT = (u, sec, spd) => .1 / sec * clamp(spd / 2.2, .5, 1.3);
// Oben gehen: zum Stück g, dort zur Richtung d mit Abstand f. true = angekommen
function walk(W, u, g, d, f, spd, press) {
  let n = nodeOf(W, u.on), left = spd * .1 / C; const D = ways(W, g); if (!n || !D.has(u.on)) return null; u.act = 0; for (let i = 0; i < 6; i++) {
    let to = d, end = f; if (u.on !== g) { let bd = 1e9; to = -1; for (const q of n.o) { const m = step(W, n, q), v = m ? D.get(m.b.id) : null; if (v != null && v < bd) { bd = v; to = q; } } if (to < 0) return null; end = .5; }
    const same = u.td === to || !u.tf, go = same ? end - u.tf : -u.tf; if (same) u.td = to; const q = D4[u.td], s = go < 0 ? -1 : 1; if (Math.abs(go) < 1e-6 && u.on === g && same) { set(W, u); return true; }
    if (!i) { let stop = 0; W.near(u.x, u.y, .95, v => { if (v === u || !v.on || v.tp || v.dead) return; const X = (v.x - u.x) * q[0] * s + (v.y - u.y) * q[1] * s; if (W.foe(u.p, v.p)) { if (X > -.05) stop = 1; } else if ((press ? v.tl === u.tl : v.mvd >= W.t - 1 && v.vx * q[0] * s + v.vy * q[1] * s > 0) && X < .36 && (X > .01 || (X > -.01 && v.id < u.id))) stop = 1; }); u.vx = q[0] * s; u.vy = q[1] * s; if (stop) return false; u.mvd = W.t; }
    const m = Math.min(left, Math.abs(go)); u.tf += m * s; left -= m; if (u.tf < 1e-6) u.tf = 0; if (u.on !== g && same && u.tf >= .5 - 1e-6) { n = step(W, n, u.td); u.on = n.b.id; u.td = (u.td + 2) % 4; u.tf = .5; } if (left <= 1e-6) break;
  } set(W, u); return false;
}
const free = (W, u, x, y) => W.pf.pass(W.pf.cell(x, y), W.pt(u));
// Fußpunkt neben dem Stück ohne Treppe: erst innen, dann irgendwo
function side(W, u, n, X, Y) { let b = null, bs = 1e9; for (let d = 0; d < 4; d++) { if (n.l[d]) continue; const x = n.b.cx + D4[d][0] * FOOT, y = n.b.cy + D4[d][1] * FOOT; if (!free(W, u, x, y)) continue; const s = dist(x, y, X, Y); if (s < bs) { bs = s; b = [x, y]; } } return b; }
// Innen oder außen? Zwei Orte liegen auf derselben Seite, wenn der Besitzer beide ohne Tor erreicht oder beide nicht
const inside = (W, n, x, y) => (wehr(W).F.get(n.b.p)?.[W.pf.cell(x, y)] ?? 0) < FAR;
// Bester Weg hinunter Richtung (x, y): Treppe oder eigene Leiter. { n, li, x, y }
function exit(W, u, x, y) {
  const G = wehr(W), n = G.n.get(u.on), S = n && G.sec[n.sec]; if (!S) return null; const D = ways(W, u.on), want = x == null ? null : inside(W, n, x, y); let b = null, bs = 1e9; const tryIt = (m, X, Y, li) => { const k = D.get(m.b.id); if (k == null || !free(W, u, X, Y)) return; const s = k * C + (x == null ? 0 : dist(X, Y, x, y) + (inside(W, m, X, Y) !== want ? 60 : 0)); if (s < bs) { bs = s; b = { n: m, li, x: X, y: Y }; } };
  for (const m of S.st) tryIt(m, m.st.x, m.st.y, 0); for (const l of W.LD) if (l.ph === 2 && W.ally(l.p, u.p) && G.n.get(l.b)?.sec === n.sec) tryIt(G.n.get(l.b), l.x, l.y, l.id); return b;
}
function down(W, u, x, y, spd) {
  const n = nodeOf(W, u.on), e = exit(W, u, x, y); if (!e) { if (n && u.tf < .05) { const q = side(W, u, n, x ?? n.b.cx, y ?? n.b.cy); if (q) { start(u, u.on, 5, ...q); u.tk = 1; } else W._off(u); } else if (!n || walk(W, u, u.on, u.td, 0, spd) == null) W._off(u); return; }
  if (walk(W, u, e.n.b.id, u.td, 0, spd)) { if (e.li) { start(u, u.on, 5, e.x, e.y); u.li = e.li; } else start(u, u.on, 2, e.x, e.y); u.tk = 1; }
}
// Nächster Feind oben auf demselben Wehrgang, höchstens r Felder weit
function rival(W, u, r) { const n = nodeOf(W, u.on); if (!n) return null; const D = ways(W, u.on); let b = null, bs = 1e9; W.near(u.x, u.y, r * C, (v, q) => { if (!v.on || q >= bs || !W.foe(u.p, v.p) || (v.tp && v.tk < .7)) return; const k = D.get(v.on); if (k == null || k > r) return; bs = q; b = v; }); return b; }
function brawl(W, u, s, d) { let b = null, bs = d.rng ? 1.1 : 2.6; W.near(u.x, u.y, 1.7, (v, q) => { if (q < bs && W.foe(u.p, v.p) && !W.ship(v) && meets(u, v) && (v.on || u.tp)) { bs = q; b = v; } }); if (!b) return false; const c = u.cd; if (!W._fight(u, b, s, false)) return false; if (c <= 0 && u.tp > 2) u.cd *= 1.25; return true; }
const goal = (W, o) => { const e = o.id && W.id.get(o.id); return o.x != null ? [o.x, o.y] : e ? (e.k === 'b' ? [e.cx, e.cy] : [e.x, e.y]) : [null, null]; };
const chase = (W, u, e, spd) => walk(W, u, e.on, e.tf ? e.td : u.on === e.on ? u.td : 0, e.tf || 0, spd, 1);
// Ein Takt oben. false = steht wieder am Boden, der Befehl läuft normal weiter
export function onWall(W, u, p, s, d, spd, rng) {
  const b = W.id.get(u.on), n = b && stone(b) ? nodeOf(W, u.on) : null; if (!n) { W._off(u); return false; } if (u.tp == null) old(W, u, n); const o = u.o; if (u.act !== 1) u.act = 0; const near = (!d.rng || u.tp || (W.t + u.id) % 3 === 0 || u.act === 2) && brawl(W, u, s, d); if (u.dead) return true;
  if (u.tp) {
    if (near && u.tk < .98) return true; const L = u.li ? W.LD.find(l => l.id === u.li) : null; if (u.li && (!L || L.ph !== 2)) { tumble(W, u); return true; } if (L) L.u = W.t; if (u.tp === 1 && o && o.k !== 'man' && o.k !== 'storm' && o.k !== 'atk') u.tp = 2; const up = u.tp !== 2 && u.tp !== 5;
    if (up && u.tk > .84 && L && !room(W, u, b)) { u.tk = Math.min(u.tk, .9); return true; } if (climb(W, u, up ? 1 : -1, u.tp < 3 ? 1 : STURM.up * (u.tp === 5 ? .8 : 1), spd)) { if (!up) { land(W, u); if (o?.k === 'down') W._next(u); return false; } u.tp = 0; u.tk = 0; u.td = n.o[0] | 0; u.tf = 0; u.li = 0; u.tl = u.id & 1; if (L) W.ev.push(['ladtop', u.id, b.id]); set(W, u); u.hx = u.x; u.hy = u.y; } return true;
  }
  if (near) { u.tl = u.id & 1; return true; } const man = !d.rng;
  if (o?.k === 'storm') return conquer(W, u, o, n, spd, man);
  if (o?.k === 'man') { const g = W.id.get(o.id), m = g && nodeOf(W, o.id); if (!m || !stone(g)) { W._next(u); return true; } if (o.auto) { const e = rival(W, u, 9); if (e) chase(W, u, e, spd); else if (W.t - (o.t0 || 0) > 40) W._next(u); return true; } if (m.sec !== n.sec) { down(W, u, g.cx, g.cy, spd); return !!u.on; } o.sl ??= Math.max(0, seat(W, o.id, u)); const S = slots(m)[o.sl]; if (!S) { W._next(u); return true; } if (walk(W, u, o.id, S[0], S[1], spd)) { u.ps = o.id; u.sl = o.sl; W._next(u); u.hx = u.x; u.hy = u.y; } return true; }
  if (o && o.k !== 'atk') { u.ps = 0; const [x, y] = o.k === 'down' ? [null, null] : goal(W, o); down(W, u, x, y, spd); return !!u.on; }
  if (man) { if (o) { const e = W.id.get(o.id); if (!e || e.dead || e.in) { W._next(u); return true; } if (e.on && nodeOf(W, e.on)?.sec === n.sec) { chase(W, u, e, spd); return true; } u.ps = 0; down(W, u, ...goal(W, o), spd); return !!u.on; } const e = u.st === 2 ? null : rival(W, u, 6); if (e) { chase(W, u, e, spd); return true; } }
  else { const L = W.LD.length && !(o?.k === 'atk') ? W.LD.find(l => l.df?.includes(u.id) && l.ph && l.ph < 3 && nodeOf(W, l.b)?.sec === n.sec) : null; if (L) { const i = L.df.indexOf(u.id), m = nodeOf(W, L.b); if (walk(W, u, L.b, m.o[i % m.o.length], .16, spd) === false) return true; }      // Schützen eilen zur Leiter, stoßen sie um und werfen Steine
    const w = { ...s, rng: s.rng + rng }; let e = o ? W.id.get(o.id) : null; if (o && (!e || e.dead || e.in || (e.k === 'b' ? edge(u, e) : dist(u.x, u.y, e.x, e.y)) > w.rng + .3)) { W._next(u); e = null; } if (L || !home(W, u, n, spd)) { e ||= W._target(u, w, d, w.rng); if (e) W._fight(u, e, w, false); } return true; }
  home(W, u, n, spd); return true;
}
const edge = (u, b) => { const dx = Math.max(b.x * C - u.x, 0, u.x - (b.x + b.w) * C), dy = Math.max(b.y * C - u.y, 0, u.y - (b.y + b.h) * C); return Math.sqrt(dx * dx + dy * dy); };
// Zurück auf den Posten. true = unterwegs
function home(W, u, n, spd) { if (!u.ps || !nodeOf(W, u.ps) || nodeOf(W, u.ps).sec !== n.sec) { const i = seat(W, u.on, u); u.ps = u.on; u.sl = i < 0 ? 0 : i; } const S = slots(nodeOf(W, u.ps))[u.sl]; if (!S || (u.on === u.ps && u.td === S[0] && Math.abs(u.tf - S[1]) < .01)) return false; return walk(W, u, u.ps, S[0], S[1], spd) === false; }
// Schützen aus älteren Spielständen standen auf festen Plätzen (u.ws)
function old(W, u, n) { u.tp = 0; u.tk = 0; const i = u.ws < 0 ? 1 : 0, S = slots(n)[i]; u.ps = u.on; u.sl = i; u.td = S ? S[0] : 0; u.tf = S ? S[1] : 0; set(W, u); }
// Vom Boden hinauf: zur nächsten Treppe des Wehrgangs, sonst ohne Treppe am Stück selbst
export function mount(W, u, o, spd) {
  const n = nodeOf(W, o.id), S = n && stone(n.b) && wehr(W).sec[n.sec]; if (!S) return W._next(u); let m = o.s ? nodeOf(W, o.s) : null; if (!m?.st || m.sec !== n.sec) { m = null; let bs = 1e9; const D = ways(W, o.id); for (const q of S.st) { if (o.no?.includes(q.b.id)) continue; const s = dist(u.x, u.y, q.st.x, q.st.y) + (D.get(q.b.id) || 0) * C * .6; if (s < bs) { bs = s; m = q; } } o.s = m ? m.b.id : 0; u.mv = null; }
  if (m) { if (W.go(u, m.st.x, m.st.y, .3, null, spd) || dist(u.x, u.y, m.st.x, m.st.y) < .75) { const far = dist(u.x, u.y, m.st.x, m.st.y); if (far > 1.2) { (o.no ||= []).push(m.b.id); o.s = 0; return; } let busy = 0; W.near(m.st.x, m.st.y, 1.4, v => { if (v !== u && v.on === m.b.id && v.tp === 1 && v.tk < .3) busy = 1; }); if (busy) { u.act = 0; return; } start(u, m.b.id, 1, u.x, u.y); u.tk = 0; } else if (u.mv?.part && !u.mv.cut) { (o.no ||= []).push(m.b.id); o.s = 0; u.mv = null; } return; }
  if (S.st.length && o.no?.length >= S.st.length && !W.touches(u, [n.b.x, n.b.y, n.b.x, n.b.y])) return W._next(u); if (W.go(u, n.b.cx, n.b.cy, .75, [n.b.x, n.b.y, n.b.x, n.b.y], spd)) { if (u.jam === W.t || u.on) return W._next(u); start(u, n.b.id, 4, u.x, u.y); u.tk = 0; } else if (u.mv?.part && !u.mv.cut) W._next(u);      // kein Weg zur Mauer: nicht für immer davor stehen
}
function tumble(W, u) { const h = u.tk; land(W, u); u.slow = W.t + 30; u.cd = Math.max(u.cd, 1); W.ev.push(['sturz', u.id, h]); W._harm(u, STURM.fall * (.5 + h * .6), -1); }
// Das Mauerstück ist weg: wer darauf war, fällt. Trägt die Stelle niemanden (Tor statt Mauer), daneben
export function fall(W, b, hurt) { for (const u of W.U) if (u.on === b.id && !u.dead) { const h = u.tp ? u.tk : 1; u.wx = u.x; u.wy = u.y; if (!free(W, u, u.x, u.y)) W._off(u); land(W, u); if (hurt) { u.slow = W.t + 30; u.cd = Math.max(u.cd, 1.2); W.ev.push(['sturz', u.id, h]); W._harm(u, hurt * h); } } if (W.LD.length) W.LD = W.LD.filter(l => l.b !== b.id); }
// ---------- Sturm ----------
// Oben ist Platz, solange nicht zwei Verteidiger den Rand halten
function room(W, u, b) { let k = 0, own = 0; W.near(b.cx, b.cy, .5, v => { if (!v.on || v.tp || v.dead) return; if (W.foe(u.p, v.p)) k++; else if (v.mvd < W.t - 3) own++; }); return k < 2 && own < 3; }
const closed = (W, u, g) => g && !g.dead && g.done && BUILDINGS[g.t].gate && W.foe(u.p, g.p) && !g.fo && g.gm !== 2;
const gateNear = (W, u, r) => { let b = null, bd = r; for (const g of W.B) { if (!BUILDINGS[g.t].gate || !closed(W, u, g)) continue; const q = dist(g.cx, g.cy, u.x, u.y); if (q < bd && inside(W, { b: g }, u.x, u.y)) { bd = q; b = g; } } return b; };
function conquer(W, u, o, n, spd, man) {
  const e = rival(W, u, 8); if (e && man) { chase(W, u, e, spd); return true; } if (!man) { u.ps = 0; W._next(u); return true; }      // Schützen bleiben oben und schießen
  const g = W.id.get(o.g) || W.id.get(o.id), S = wehr(W).sec[n.sec], D = ways(W, u.on); let m = null, bs = 1e9; for (const q of S.st) { const s = (D.get(q.b.id) ?? 999) * C + (g ? dist(q.st.x, q.st.y, g.cx, g.cy) : 0); if (s < bs && free(W, u, q.st.x, q.st.y)) { bs = s; m = q; } } o.ph = 1; if (!m) { const f = wehr(W).F.get(n.b.p); if (u.tf > .05) { walk(W, u, u.on, u.td, 0, spd); return true; } let q = null, qs = 1e9; for (let d = 0; d < 4; d++) { if (n.l[d]) continue; const x = n.b.cx + D4[d][0] * FOOT, y = n.b.cy + D4[d][1] * FOOT, v = f ? f[W.pf.cell(x, y)] : 0; if (free(W, u, x, y) && v < qs) { qs = v; q = [x, y]; } } if (!q) W._off(u); else { start(u, u.on, 5, ...q); u.tk = 1; } return !!u.on; }
  if (walk(W, u, m.b.id, u.td, 0, spd)) { start(u, u.on, 2, m.st.x, m.st.y); u.tk = 1; } return true;
}
// Befehl „Mauer erstürmen“: b = feindliches Mauerstück oder Tor. Leitern kosten Holz und werden vor Ort gezimmert; je fünf Mann eine, höchstens sechs. Antwort: Anzahl der Leitern oder Grund
export function storm(W, pi, b, L, queue) {
  const p = W.P[pi], N = W.N; L = L.filter(u => climber(u)); if (!L.length) return { why: 'no' }; const gate = BUILDINGS[b.t].gate; let n0 = gate ? null : nodeOf(W, b.id); if (gate) { let bd = 1e9; for (const n of wehr(W).n.values()) { if (!stone(n.b) || n.b.p !== b.p) continue; const q = dist(n.b.cx, n.b.cy, b.cx, b.cy); if (q < bd && q < 12) { bd = q; n0 = n; } } } if (!n0 || !stone(n0.b)) return { why: 'noStorm' };
  const lead = L.filter(u => !u.on)[0], G = wehr(W); const up = L.filter(u => u.on), gnd = L.filter(u => !u.on); for (const u of up) W._order(u, { k: 'storm', id: b.id, g: gate ? b.id : 0, l: 0, ph: 0 }, queue); if (!lead) return { n: 0 };
  let mx = 0, my = 0; for (const u of gnd) { mx += u.x / gnd.length; my += u.y / gnd.length; } if (inside(W, n0, mx, my) && G.sec[n0.sec].st.length) { let m = null, bs = 1e9; for (const q of G.sec[n0.sec].st) { const v = dist(q.st.x, q.st.y, mx, my); if (v < bs) { bs = v; m = q.st; } } const x = Math.floor(m.x / C), y = Math.floor(m.y / C), D = W.pf.find(W.pf.cell(lead.x, lead.y), [x, y, x, y], W.pt(lead), 1); if (!D.part && D.length < bs / C * 1.1 + 2) {      // Treppe auf ihrer Seite: Leitern unnötig. Liegt sie hinter einer offenen Mauer, doch mit Leitern
     for (const u of gnd) W._order(u, { k: 'storm', id: b.id, g: gate ? b.id : 0, l: 0, ph: gate || gateNear(W, u, 14) ? 1 : 2, w: n0.b.id }, queue); return { n: 0 }; } }
  // Plätze für Leitern: vom Ziel aus nach beiden Seiten, zwei Felder Abstand, auf der Seite der Angreifer, nicht vor einem Mauertürmchen (walls.js plan: jedes fünfte Feld)
  const want = Math.max(1, Math.min(STURM.max, Math.ceil(gnd.length / STURM.men))), Q = [n0], see = new Map([[n0, 0]]), P = [], busy = l => W.LD.some(q => q.ph < 3 && Math.abs(q.x - l[1]) + Math.abs(q.y - l[2]) < 1.6), out = inside(W, n0, mx, my) ? 0 : 1; let tries = 0;
  for (let h = 0; h < Q.length && P.length < want && see.get(Q[h]) < 14; h++) { const n = Q[h]; if (n.o.length === 2 && !n.l.includes(2) && !(n.l[0] && n.l[2] && n.b.x % 5 === 0) && !(n.l[1] && n.l[3] && n.b.y % 5 === 0) && P.every(q => Math.abs(q[0].b.x - n.b.x) + Math.abs(q[0].b.y - n.b.y) > 1)) { let c = null, cs = 1e9; for (let d = 0; d < 4; d++) { if (n.l[d]) continue; const x = n.b.cx + D4[d][0] * FOOT, y = n.b.cy + D4[d][1] * FOOT; if (!free(W, lead, x, y)) continue; const s = dist(x, y, mx, my) + (inside(W, n, x, y) === !out ? 0 : 50); if (s < cs) { cs = s; c = [n, x, y, d]; } } if (c && !busy(c) && tries < 8) { tries++; const g = W.pf.cell(c[1], c[2]), r = W.pf.find(W.pf.cell(lead.x, lead.y), [g % N, (g / N) | 0, g % N, (g / N) | 0], W.pt(lead), 0); if (!r.part) P.push(c); } } for (const d of n.o) { const m = step(W, n, d); if (m && m.sec === n0.sec && !see.has(m)) { see.set(m, see.get(n) + 1); Q.push(m); } } }
  if (!P.length) return { why: 'noStorm' }; const L0 = []; for (const [n, x, y, d] of P) { if (!W.can(p, LADDER)) break; W._pay(p, LADDER); const l = { id: W.nid++, p: pi, b: n.b.id, d, x, y, ph: 0, k: 0, w: 0, n: 0, t: W.t, u: W.t }; W.LD.push(l); L0.push(l); } if (!L0.length) return { why: 'poor' };
  gnd.sort((a, c) => (UNITS[a.t].rng ? 1 : 0) - (UNITS[c.t].rng ? 1 : 0) || a.id - c.id); gnd.forEach((u, i) => W._order(u, { k: 'storm', id: b.id, g: gate ? b.id : 0, l: L0[i % L0.length].id, ph: 0 }, queue)); W.ev.push(['storm', pi, n0.b.cx, n0.b.cy]); return { n: L0.length };
}
// Befehl am Boden
export function stormStep(W, u, o, s, d, spd) {
  if (o.ph === 2) { const n = nodeOf(W, o.w); if (!n) return W._next(u); mount(W, u, Object.assign(o, { tid: o.id, id: o.w }), spd); if (u.o === o) o.id = o.tid; return; }      // schon drinnen: über die Treppe
  const foe = !u.tor && ((W.t + u.id) % 5 === 0 || u.tgt) ? W._target(u, s, d, d.rng ? s.rng : o.ph === 1 ? 5 : 2.4) : null; if (foe && foe.k === 'u' && W._fight(u, foe, s, o.ph === 1 && !d.rng)) return;
  if (o.ph === 1) { let g = o.g ? W.id.get(o.g) : null; if (!closed(W, u, g)) { g = o.g && !g ? null : gateNear(W, u, 15); o.g = g ? g.id : 0; } if (!g) return W._next(u); if (W.go(u, g.cx, g.cy, 1, [g.x, g.y, g.x + g.w - 1, g.y + g.h - 1], spd)) { if (u.jam === W.t) return W._next(u); u.act = 1; u.vx = g.cx - u.x; u.vy = g.cy - u.y; g.fk = (g.ft >= W.t - 5 ? g.fk || 0 : 0) + (g.ft === W.t ? .04 : .1); g.ft = W.t; if (g.fk >= STURM.gate) { g.fo = 1; g.fk = 0; W._bars(g); W._open(g); W.ev.push(['tor', g.id, u.p]); W._next(u); } } return; }
  const l = W.LD.find(q => q.id === o.l); if (!l) { const m = W.LD.find(q => q.p === u.p && q.ph < 3 && dist(q.x, q.y, u.x, u.y) < 16); if (m) { o.l = m.id; return; } return W._next(u); }
  const D = dist(u.x, u.y, l.x, l.y); if (l.ph === 2 && D < 1.35) { let busy = 0; W.near(l.x, l.y, 1.6, v => { if (v.li === l.id && v.tk < .3) busy = 1; }); if (!busy) { start(u, l.b, 3, u.x, u.y); u.tk = 0; u.li = l.id; l.u = W.t; return; } }
  if (l.ph === 0 && carrier(W, l) === u) { if (W.go(u, l.x, l.y, .3, null, spd * .8) || D < .5) { l.ph = 1; l.t = W.t; } else if (u.jam === W.t || (u.mv?.part && !u.mv.cut)) { drop(W, l); W._next(u); } return; }
  const k = u.id % 7, q = D4[l.d], r = l.ph === 2 ? .5 + k * .1 : 1.1 + (k % 3) * .7, z = l.ph === 2 ? (k % 3 - 1) * .35 : (k - 3) * .5; W.go(u, l.x + q[0] * r - q[1] * z, l.y + q[1] * r + q[0] * z, l.ph === 2 ? .3 : .8, null, spd); if (!u.mv) { u.vx = -q[0]; u.vy = -q[1]; } l.u = W.t;
}
export function carrier(W, l) { for (const u of W.U) if (!u.dead && !u.on && u.p === l.p && u.o?.k === 'storm' && u.o.l === l.id && !u.o.ph) return u; return null; }
const drop = (W, l) => { W.LD = W.LD.filter(q => q !== l); };
// Je Takt: Mauerplan erneuern, Leitern aufrichten und umstoßen, Verteidiger eilen hinauf
export function sturmTick(W) {
  if (W.wgd && W.t % 5 === 0) wehr(W); if (W.LD.length) for (const l of W.LD.slice()) {
    const b = W.id.get(l.b); if (!b) { drop(W, l); continue; } if (l.ph === 0) { const c = carrier(W, l); if (c) { l.cx = c.x; l.cy = c.y; l.u = W.t; } else if (W.t - l.u > 50) drop(W, l); continue; }
    if (l.ph === 1) { if ((W.t + l.id) % 5 === 0) guard(W, l, b); let k = 0; W.near(l.x, l.y, 2, v => { if (v.p === l.p && v.o?.k === 'storm' && !v.on) k++; }); if (k) { l.k = Math.min(1, l.k + .1 / STURM.rise * (k > 1 ? 1 : .6)); l.u = W.t; } else if (W.t - l.u > 60) { drop(W, l); continue; } if (l.k >= 1) { l.ph = 2; l.w = 0; l.t = W.t; W.ev.push(['ladup', l.id, l.x, l.y]); } continue; }
    if (l.ph === 3) { if (l.n > 2 ? W.t - l.t > 60 : W.t - l.t > 25 && !!nextTo(W, l)) { if (l.n > 2) drop(W, l); else { l.ph = 1; l.k = 0; l.u = W.t; } } else if (W.t - l.t > 200) drop(W, l); continue; }
    if ((W.t + l.id) % 5 === 0) guard(W, l, b); let men = 0, bow = 0, own = 0, on = 0; W.near(b.cx, b.cy, 1.9, v => { if (!v.on || v.dead) return; if (v.li === l.id) { on++; return; } if (v.tp) return; const q = dist(v.x, v.y, b.cx, b.cy); if (W.foe(l.p, v.p)) { if (q < .95) { if (UNITS[v.t].rng) bow++; else men++; } } else if (q < 1.3) own++; }); if (on) { l.u = W.t; rocks(W, l, b); }
    if ((men || bow) && !own) { l.w += .1 * Math.min(1.4, (men > 1 ? 1.4 : men) + Math.min(2, bow) * STURM.weak) / (STURM.push + on * .9); if (l.w >= 1) { l.ph = 3; l.k = 0; l.w = 0; l.n++; l.t = W.t; W.ev.push(['ladfall', l.id, l.x, l.y, l.d]); for (const u of W.U) if (u.li === l.id && u.on && !u.dead) tumble(W, u); } } else l.w = Math.max(0, l.w - .03); if (W.t - l.u > 450) drop(W, l);
  }
  if (W.t % 10 === 0) alarm(W);
}
// Bis zu zwei Schützen oben kümmern sich um eine Leiter in ihrer Nähe
function guard(W, l, b) { const G = wehr(W), n = G.n.get(l.b), L = []; if (!n) return; W.near(b.cx, b.cy, STURM.help, (v, q) => { if (v.on && !v.tp && !v.dead && UNITS[v.t].rng && W.foe(l.p, v.p) && v.o?.k !== 'man' && G.n.get(v.on)?.sec === n.sec && !W.LD.some(m => m !== l && m.ph < 3 && m.df?.includes(v.id))) L.push([l.df?.includes(v.id) ? q - 4 : q, v.id]); }); L.sort((a, c) => a[0] - c[0] || a[1] - c[1]); l.df = L.slice(0, 2).map(q => q[1]); }
// Wer als Schütze über der Leiter steht, wirft Steine auf den Obersten, der noch klettert
function rocks(W, l, b) { if (!l.df?.length) return; for (const id of l.df) { const v = W.id.get(id); if (!v || v.dead || v.on !== l.b || v.tp || (W.t + id * 3) % STURM.stone) continue; let e = null; W.near(b.cx, b.cy, 1.9, u => { if (u.li === l.id && u.tp === 3 && !u.dead && (!e || u.tk > e.tk || (u.tk === e.tk && u.id < e.id))) e = u; }); if (!e) return; W.ev.push(['stein', v.id, e.id]); W._harm(e, STURM.rock, v.p); } }
const nextTo = (W, l) => { let k = null; W.near(l.x, l.y, 5, v => { if (!v.on && v.p === l.p && v.o?.k === 'storm' && v.o.l === l.id) k = v; }); return k; };
// Feinde auf der eigenen Mauer: untätige Nahkämpfer in der Nähe laufen die Treppe hinauf und kommen danach zurück (nicht bei „Stellung halten“)
function alarm(W) {
  const S = new Map(); for (const v of W.U) if (v.on && !v.dead && (!v.tp || v.tk > .5)) { const b = W.id.get(v.on), n = b && W.foe(b.p, v.p) ? nodeOf(W, v.on) : null; if (n && n.sec >= 0) { const q = S.get(n.sec); if (q) q.n++; else S.set(n.sec, { n: 1, v, b }); } } if (!S.size) return;
  for (const [, q] of S) { let have = 0; for (const u of W.U) if (!u.dead && u.o?.auto && nodeOf(W, u.o.id)?.sec === nodeOf(W, q.b.id).sec) have++; let need = Math.min(8, q.n * 2) - have; if (need > 0) for (const u of W.U) { if (need <= 0) break; if (u.dead || u.in || u.on || u.o || u.gr || u.st > 1 || UNITS[u.t].rng || hero(u.t) || !climber(u) || !W.ally(u.p, q.b.p) || dist(u.x, u.y, q.v.x, q.v.y) > 10) continue; const x = u.hx, y = u.hy; W._order(u, { k: 'man', id: q.b.id, auto: 1, t0: W.t }); u.q = [{ k: 'move', x, y }]; need--; } }
}
// Von innen geöffnetes Tor: bleibt offen, bis ein Verteidiger ohne Feinde in der Nähe daran steht und es wieder schließt
export function shut(W, b) { let foe = 0, own = 0; W.near(b.cx, b.cy, 6, u => { if (u.on) return; if (W.foe(b.p, u.p)) foe = 1; else if (dist(u.x, u.y, b.cx, b.cy) < 3.4) own = 1; }); if (!foe && own) { b.fo = 0; W._bars(b); } return !b.fo; }
// Treppen auf die andere Seite (ganzer Zug)
export function flip(W, b) { const n0 = nodeOf(W, b.id); if (!n0) return 0; const Q = [n0], see = new Set(Q); for (let h = 0; h < Q.length; h++) for (const d of Q[h].o) { const m = step(W, Q[h], d); if (m && m.b.p === b.p && !see.has(m) && (m.o.length < 3 || Q[h].o.length < 3)) { see.add(m); Q.push(m); } } const v = b.fl ? 0 : 1; for (const n of Q) if (v) n.b.fl = 1; else delete n.b.fl; W.wgd = Math.max(W.wgd | 0, 1); return Q.length; }
export function wehrSum(W, m) { for (const u of W.U) if (u.on) { m(u.on + (u.tp | 0) * 7 + (u.td | 0) * 31); m((u.tf || 0) * 16 + (u.tk || 0)); } for (const l of W.LD) { m(l.id + l.ph * 5 + l.n * 11); m(l.k + l.w * 3); for (const i of l.df || []) m(i); } for (const b of W.B) if (b.fo || b.fl || b.fk) m(b.id + (b.fo || 0) * 3 + (b.fl || 0) * 5 + (b.fk || 0)); }
