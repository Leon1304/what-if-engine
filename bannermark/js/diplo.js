// Diplomatie (cfg.dip): Waffenstillstand, Tribut, Bündnis, Kündigung und Verrat zwischen Parteien, dazu Rohstoffe senden und die Entscheidungen der Computergegner.
// Partei = festes Team aus dem Menü (allein spielend: man selbst). Verträge gelten für die ganze Partei, feste Teams selbst sind unkündbar. Rechnet auf allen Geräten gleich (kein Zufall außer hash).
// W.dip fehlt ohne Schalter und bei alten Spielständen: Dann läuft nichts hiervon, und W.pax/pf.kin sind null. Bild und Texte: diploui.js, diptext.js. Prüfung: tools/diplomatie.mjs
//   r     { 'a.b' (a < b): { k: 'truce' | 'ally', t0, T Ende (nur truce), q Ende nach Kündigung, by wer gekündigt hat, last 1 = nur noch diese zwei übrig, ok 1 = gefestigt, pay [von, an, r, n], w Vorwarnung kam } }
//   rep   Ruf je Partei 0–100 · tr Vertrauen { 'a.b': wie sehr a der Partei b traut, −100–100 } · done/brk gehaltene und gebrochene Verträge je Partei · shame bis wann ehrlos
//   n     Waffenstillstände je Paar, 't' + a.b gezahlte Tribute · cd Sperre je Paar bis Takt · off offene Angebote { id, k, a, b, pay, ask [r, n], at Antwort der KI ab, T Ablauf } · ai Merkzettel der KI je Spieler
import { UNITS, C } from './data.js'; import { hash, clamp } from './num.js'; import { pactLove } from './w3a.js';
const MIN = 600;
export const DIP = { truce: 5 * MIN, notice: MIN, solid: 5 * MIN, max: 3, late: 40 * MIN, offer: 450, gap: 150, cool: [2 * MIN, 3 * MIN, 5 * MIN], shame: 900, weak: .85, rep: 70, fall: 35, few: 10, most: 5000, soon: 4 * MIN };      // Takte (10 je Sekunde). cool: Sperre nach Ablauf, Kündigung, Bruch · few/most = kleinster und größter Betrag
const pair = (a, b) => (a < b ? a + '.' + b : b + '.' + a), COST = [1, 1, 1.3, 1.2];
export const teams = W => [...new Set(W.P.filter(p => p.alive).map(p => p.team))].sort((a, b) => a - b);      // lebende Parteien
export const pactOf = (W, T, U) => W.dip?.r[pair(T, U)] || null;
export const partners = (W, T) => Object.entries(W.dip?.r || {}).map(([k, p]) => { const [a, b] = k.split('.').map(Number); return a === T ? [b, p] : b === T ? [a, p] : null; }).filter(Boolean);
export const repOf = (W, T) => W.dip.rep[T] ?? DIP.rep, trust = (W, T, U) => W.dip.tr[T + '.' + U] || 0;
const feel = (W, T, U, n) => { const k = T + '.' + U; W.dip.tr[k] = clamp((W.dip.tr[k] || 0) + n, -100, 100); }, fame = (W, T, n) => { W.dip.rep[T] = clamp(repOf(W, T) + n, 0, 100); };
// Wer spricht für eine Partei? Ein lebender Mensch (der gemeinte zuerst), sonst der gemeinte Computer, sonst der erste
export function voice(W, T, want = -1) { const L = W.P.filter(p => p.alive && p.team === T), H = L.filter(p => p.ai < 0), S = H.length ? H : L; return S.find(p => p.i === want) || S[0] || null; }
// Heeresstärke einer Partei: Wert der kämpfenden Truppen. Das Fenster zeigt davon nur grobe Stufen
export function might(W, T) { let s = 0; for (const u of W.U) if (!u.dead && u.p >= 0 && W.P[u.p].team === T) { const d = UNITS[u.t]; if (d.atk && u.t !== 'worker' && u.t !== 'scout') s += (d.cost[0] + d.cost[1] + d.cost[2] * 1.3 + d.cost[3]) / 100; } return s; }
export const solid = (W, p) => !!p && p.k === 'ally' && !p.q && W.t - p.t0 >= DIP.solid;
export const won = (W, p) => !!W.over && (p.team === W.over.team || p.team === W.over.also);

// ---------- Zustand ----------
export function init(W) { W.dip = null; W.pax = null; if (W.cfg.dip && !W.cfg.sand) { W.dip = { r: {}, rep: {}, tr: {}, n: {}, cd: {}, done: {}, brk: {}, shame: {}, off: [], id: 1, ai: {} }; link(W); } }
export function load(W, s) { W.dip = s.dip || null; W.pax = null; W.pf.kin = W.sea.kin = null; if (W.dip) link(W); }
// Verträge in die schnelle Tabelle übertragen (World.foe, Paths.pass). Wege neu rechnen, weil sich Tore für Verbündete öffnen
function link(W) { const n = 16, M = Array.from({ length: n }, () => new Uint8Array(n)); for (const k in W.dip.r) { const [a, b] = k.split('.').map(Number); if (a < n && b < n) M[a][b] = M[b][a] = W.dip.r[k].k === 'ally' ? 2 : 1; } W.pax = M; W.pf.kin = W.sea.kin = M; W.pf.ver++; W.sea.ver++; }
export function sum(W, m) { const D = W.dip; for (const k in D.r) { const p = D.r[k]; m(p.t0 + (p.k === 'ally' ? 7 : 3)); m((p.T || 0) + (p.q || 0)); } for (const k in D.rep) m(D.rep[k]); for (const k in D.tr) m(D.tr[k]); for (const o of D.off) m(o.id * 64 + o.a * 8 + o.b); m(D.id); }

// ---------- Regeln ----------
// Warum geht dieser Vertrag gerade nicht? '' = er geht. Dieselben Gründe zeigt das Fenster
export function why(W, pi, to, k) {
  const D = W.dip, p = W.P[pi], q = W.P[to]; if (!D) return 'dipOff'; if (!p?.alive || !q?.alive || p === q) return 'no'; const T = p.team, U = q.team, r = pactOf(W, T, U);
  if (k === 'aid') return !W.ally(pi, to) ? 'dipOnlyAlly' : D.off.some(o => o.a === pi && o.b === to) ? 'dipOpen' : ''; if (T === U) return 'dipTeam'; if (p.ai >= 0 && voice(W, T, pi) !== p) return 'dipVoice';
  if (k === 'end') return !r ? 'dipNone' : r.q ? 'dipEnding' : ''; if (k === 'break') return r ? '' : 'dipNone';
  if (D.off.some(o => W.P[o.a].team === T && W.P[o.b].team === U)) return 'dipOpen';
  if (k === 'tribute') return r ? 'dipPeace' : (D.cd['t' + T + '.' + U] || 0) > W.t ? 'dipCool' : '';
  if (W.t + DIP.notice >= DIP.late) return 'dipLate'; if ((D.shame[T] || 0) + DIP.cool[2] > W.t && D.shame[T]) return 'dipShame'; if (r && (k === r.k || k === 'truce')) return 'dipHas'; if (!r && (D.cd[pair(T, U)] || 0) > W.t) return 'dipCool';
  if (k === 'truce') return (D.n[pair(T, U)] || 0) >= DIP.max ? 'dipMax' : '';
  if (teams(W).length < 3) return 'dipFew'; if (partners(W, T).some(x => x[1].k === 'ally')) return 'dipTwo'; return partners(W, U).some(x => x[1].k === 'ally') ? 'dipTwoU' : '';
}
const sumOf = v => { const r = v?.[0], n = Math.floor(v?.[1]); return Number.isInteger(r) && r >= 0 && r < 4 && n >= DIP.few ? [r, Math.min(DIP.most, n)] : null; };
const gone = (W, f) => { W.dip.off = W.dip.off.filter(o => !f(o)); }, sides = (W, o, T, U) => { const a = W.P[o.a].team, b = W.P[o.b].team; return (a === T && b === U) || (a === U && b === T); };
const say = (W, ...e) => W.ev.push(['dip', ...e]);
// Befehl { c: 'dip', k, to, pay: [r, n], ask: [r, n], id }. Antwort '' = erledigt, sonst der Grund
export function act(W, pi, a) {
  const D = W.dip, p = W.P[pi]; if (!D) return 'dipOff';
  if (a.k === 'yes' || a.k === 'no' || a.k === 'pull') {
    const o = D.off.find(o => o.id === a.id); if (!o) return 'dipGone'; if (a.k === 'pull') { if (o.a !== pi) return 'no'; gone(W, x => x === o); return ''; } if (o.b !== pi && !(p.ai < 0 && o.k !== 'aid' && W.P[o.b].team === p.team)) return 'no';
    if (a.k === 'no') { gone(W, x => x === o); refuse(W, o, pi, ''); return ''; } return accept(W, o, pi);
  }
  const to = a.to | 0, no = why(W, pi, to, a.k); if (no) return no; const T = p.team, U = W.P[to].team;
  if (a.k === 'end') { const r = pactOf(W, T, U); r.q = Math.min(r.T || 1e9, W.t + DIP.notice); r.by = pi; r.w = 1; feel(W, U, T, -4); say(W, 'quit', pi, voice(W, U, to).i); return ''; }
  if (a.k === 'break') { betray(W, pi, U); return ''; }
  if (!['truce', 'ally', 'aid', 'tribute'].includes(a.k)) return 'no'; const G = D.ai['g' + pi + '.' + to] || 0; if (G > W.t) return 'dipWait';
  const pay = a.k === 'truce' ? sumOf(a.pay) : null, ask = a.k === 'ally' || pay ? null : sumOf(a.ask); if ((a.k === 'aid' || a.k === 'tribute') && !ask) return 'no'; if (pay && p.res[pay[0]] < pay[1]) return 'poor';
  const b = a.k === 'aid' ? W.P[to] : voice(W, U, to), id = D.id++; D.ai['g' + pi + '.' + to] = W.t + DIP.gap; D.off.push({ id, k: a.k, a: pi, b: b.i, pay, ask, at: W.t + 15 + Math.floor(hash(W.t, pi, id) * 20), T: W.t + DIP.offer }); say(W, 'offer', pi, b.i, id, a.k, pay, ask); return '';
}
function refuse(W, o, pi, w) { const T = W.P[o.a].team, U = W.P[pi].team; if (o.k === 'tribute') { feel(W, U, T, -8); feel(W, T, U, -4); W.dip.cd['t' + T + '.' + U] = W.t + DIP.cool[0]; } else if (o.k !== 'aid') feel(W, T, U, -2); say(W, 'no', pi, o.a, o.k, w); }
function move(W, a, b, r, n) { W.P[a].res[r] -= n; W.P[b].res[r] += n; say(W, 'pay', a, b, r, n); }
function accept(W, o, pi) {
  const D = W.dip, A = W.P[o.a], B = W.P[pi], T = A.team, U = B.team; if (o.pay && A.res[o.pay[0]] < o.pay[1]) { gone(W, x => x === o); return 'dipBroke'; } if (o.ask && B.res[o.ask[0]] < o.ask[1]) return 'poor'; gone(W, x => x === o); delete D.ai['g' + o.a + '.' + o.b];      // angenommen: gleich weiterreden dürfen
  if (o.k !== 'aid') { const no = why(W, o.a, pi, o.k); if (no) return no; } else if (!W.ally(o.a, pi)) return 'dipOnlyAlly';
  if (o.k === 'aid') { gift(W, B, A, ...o.ask); B.res[o.ask[0]] -= o.ask[1]; A.res[o.ask[0]] += o.ask[1] * .9; W.ev.push(['gift', pi, o.a, ...o.ask]); return ''; }
  if (o.pay) move(W, o.a, pi, ...o.pay); if (o.ask) move(W, pi, o.a, ...o.ask); if (o.k === 'tribute') { feel(W, U, T, -6); D.cd['t' + T + '.' + U] = W.t + DIP.cool[2]; D.n['t' + T + '.' + U] = (D.n['t' + T + '.' + U] || 0) + 1; return ''; }
  const old = pactOf(W, T, U); D.r[pair(T, U)] = { k: o.k, t0: W.t, ...(o.k === 'truce' ? { T: Math.min(W.t + DIP.truce, DIP.late) } : {}), ...(o.pay ? { pay: [o.a, pi, ...o.pay] } : o.ask ? { pay: [pi, o.a, ...o.ask] } : {}) };
  if (o.k === 'truce') D.n[pair(T, U)] = (D.n[pair(T, U)] || 0) + 1; else if (old) kept(W, T, U); feel(W, T, U, 5); feel(W, U, T, 5); gone(W, x => sides(W, x, T, U)); link(W); calm(W, T, U); say(W, o.k, o.a, pi); return '';
}
const kept = (W, T, U) => { const D = W.dip; for (const [a, b] of [[T, U], [U, T]]) { D.done[a] = (D.done[a] || 0) + 1; fame(W, a, 6); feel(W, a, b, 8); } };
function drop(W, T, U, cool) { const D = W.dip, p = D.r[pair(T, U)]; delete D.r[pair(T, U)]; D.cd[pair(T, U)] = W.t + cool; link(W); if (p.k === 'ally') part(W, T, U); }
// Sofortiger Bruch: Ruf und Vertrauen fallen, Truppen 90 s lang 15 % schwächer, fünf Minuten keine neuen Verträge, erhaltener Tribut geht zurück
function betray(W, pi, U) {
  const D = W.dip, T = W.P[pi].team, r = pactOf(W, T, U), v = voice(W, U); fame(W, T, -DIP.fall); D.brk[T] = (D.brk[T] || 0) + 1; D.shame[T] = W.t + DIP.shame; for (const X of teams(W)) if (X !== T) feel(W, X, T, X === U ? -60 : -20);
  if (r.pay && W.P[r.pay[1]].team === T) { const [a, b, k, n] = r.pay, m = Math.floor(Math.min(n, W.P[b].res[k])); if (m > 0) move(W, b, a, k, m); } drop(W, T, U, DIP.cool[2]); gone(W, o => W.P[o.a].team === T); say(W, 'break', pi, v ? v.i : pi, r.k);
}
export const weak = (W, p) => (p >= 0 && (W.dip.shame[W.P[p].team] || 0) > W.t ? DIP.weak : 1);
export function gift(W, p, q, r, n) { if (p.team !== q.team) feel(W, q.team, p.team, Math.min(15, n * COST[r] / (14 + 5 * q.age))); }
export function grudge(W, by, v, n) { if (by >= 0 && v >= 0 && W.P[by].team !== W.P[v].team && trust(W, W.P[v].team, W.P[by].team) > -50) feel(W, W.P[v].team, W.P[by].team, -n); }
// Wer steht an einem Handelsposten oder Ort? Verbündete zählen als einer; dem Vertragspartner nimmt man nichts weg
export function held(W, n, own) {
  let L = Object.keys(n); if (L.length > 1 && L.every(a => L.every(b => W.kin(+a, +b)))) { const o = own >= 0 ? String(W.P[own].team) : ''; let b = L[0]; for (const k of L) if (n[k].v > n[b].v) b = k; L = [L.includes(o) ? o : b]; }
  if (L.length === 1 && own >= 0) { const U = W.P[own].team; if (+L[0] !== U && !W.war(+L[0], U)) return []; } return L;
}
// Frieden: laufende Angriffe aufeinander abbrechen, Heere der Computer gehen heim
function calm(W, T, U) {
  const theirs = (p, id) => { const e = W.id.get(id); return !!e && e.p >= 0 && W.pals(p, e.p); };
  for (const u of W.U) { if (u.dead || u.p < 0 || ![T, U].includes(W.P[u.p]?.team)) continue; if (u.tgt && theirs(u.p, u.tgt)) u.tgt = 0; if (u.q.length) u.q = u.q.filter(o => !(o.k === 'atk' && theirs(u.p, o.id))); if (u.o?.k === 'atk' && theirs(u.p, u.o.id)) W._next(u); }
  for (const g of W.G.values()) if ([T, U].includes(W.P[g.p]?.team)) { g.ex = g.ey = null; }
  for (const p of W.P) { const A = p.ad; if (!p.alive || p.ai < 0 || !A || ![T, U].includes(p.team)) continue; const t = A.tgt, O = p.team === T ? U : T, own = t && (W.id.get(t.id)?.p ?? A.known[t.id]?.[3] ?? W.P.find(q => Math.abs(q.base[0] * C - t.x) < 1 && Math.abs(q.base[1] * C - t.y) < 1)?.i); const hit = (A.st === 'attack' || A.st === 'ship') && !t?.mark && own >= 0 && W.P[own].team === O, at = A.fr || [p.base[0] * C, p.base[1] * C];
    const go = L => { if (L.length) W._group(L, at[0], at[1], 'move', false, 0, {}); }, of = I => I.map(i => W.id.get(i)).filter(u => u && !u.dead && !u.in); if (hit) { const L = W.U.filter(u => u.p === p.i && !u.dead && !u.in && UNITS[u.t].atk && !['worker', 'scout', 'pathf', 'pathr'].includes(u.t) && !W.ship(u)), S = W.U.filter(u => u.p === p.i && !u.dead && u.inn?.length); for (const s of S) W._order(s, { k: 'unload', x: at[0], y: at[1] }); A.st = 'home'; A.back = W.t; go(L.filter(u => W.regOf(u) === W.reg[W.pf.cell(at[0], at[1])])); }
    if (A.raid.length) { go(of(A.raid)); A.raid = []; } if (A.pl) { go(of(A.pl.u)); A.pl = null; } }
}
// Ende eines Bündnisses: Wer beim anderen auf der Mauer, im Haus oder an Bord ist, steigt aus
function part(W, T, U) {
  const other = (u, p) => p >= 0 && u.p >= 0 && W.P[u.p].team !== W.P[p].team && [T, U].includes(W.P[u.p].team) && [T, U].includes(W.P[p].team), inn = b => [...new Set((b.inn || []).map(i => W.id.get(i)).filter(u => u && other(u, b.p)).map(u => u.p))];
  for (const b of W.B) if (!b.dead) for (const p of inn(b)) W._eject(b, null, p);
  for (const s of W.U) if (!s.dead && s.inn?.length) for (const p of inn(s)) { const c = W.pf.near(Math.floor(s.x / C), Math.floor(s.y / C), W.team(p)); s.inn = s.inn.filter(i => { const u = W.id.get(i); if (!u || u.p !== p) return !!u; u.in = 0; u.x = (c % W.N + .5) * C; u.y = (((c / W.N) | 0) + .5) * C; u.hx = u.x; u.hy = u.y; u.mv = null; return false; }); }
  for (const u of W.U) { if (u.dead || u.p < 0) continue; if (u.on && other(u, W.id.get(u.on)?.p ?? -1)) W._off(u); if (u.o?.k === 'trade' && other(u, W.id.get(u.o.b)?.p ?? -1)) W._next(u); if (u.o?.k === 'enter' || u.o?.k === 'man' || u.o?.k === 'board') { if (other(u, W.id.get(u.o.id)?.p ?? -1)) W._next(u); } }
}
// ---------- Sieg ----------
// Nur ein gefestigtes Bündnis (5 Minuten, ungekündigt) gewinnt gemeinsam. Sind nur noch zwei frische Verbündete übrig, läuft das Bündnis in einer Minute aus, dann entscheiden die Waffen
export const also = (W, T) => { const q = partners(W, T).find(([U, p]) => solid(W, p) && W.P.some(o => o.alive && o.team === U)); return q ? { also: q[0] } : {}; };
export function shared(W, S) { if (S.size !== 2) return; const [a, b] = [...S].sort((x, y) => x - y), p = pactOf(W, a, b); if (p?.k !== 'ally') return; if (solid(W, p)) return W._win(a, 'all'); if (!p.q) { p.q = W.t + DIP.notice; p.last = 1; p.w = 1; say(W, 'last', voice(W, a).i, voice(W, b).i); } }

// ---------- Jede Sekunde ----------
export function second(W) {
  const D = W.dip, t = W.t, live = teams(W); for (const k of Object.keys(D.r)) {
    const [a, b] = k.split('.').map(Number), p = D.r[k]; if (!live.includes(a) || !live.includes(b)) { delete D.r[k]; link(W); continue; } const x = voice(W, a).i, y = voice(W, b).i, end = p.q || p.T; if (p.k === 'ally' && !p.ok && solid(W, p)) { p.ok = 1; say(W, 'solid', x, y); }
    if (end && !p.w && end - t <= 600) { p.w = 1; say(W, 'warn', x, y, Math.round((end - t) / 10)); } if (end && t >= end) { if (!p.q || p.last) kept(W, a, b); drop(W, a, b, p.last ? 0 : p.q ? DIP.cool[1] : DIP.cool[0]); say(W, 'end', x, y, p.k); }
  }
  for (const o of D.off.slice()) { const A = W.P[o.a], B = W.P[o.b]; if (!A.alive || !B.alive) { gone(W, x => x === o); continue; } if (t >= o.T) { gone(W, x => x === o); refuse(W, o, o.b, 'dipLapsed'); continue; } if (B.ai >= 0 && t >= o.at) { const v = o.k === 'aid' || voice(W, B.team, B.i) === B ? judge(W, o, B.i) : { ok: false, why: '' }; if (!(v.ok && !accept(W, o, B.i))) { if (D.off.includes(o)) gone(W, x => x === o); refuse(W, o, B.i, v.ok ? '' : v.why); } } }
  if (t % 200 === 0) for (const T of live) if (repOf(W, T) < DIP.rep) fame(W, T, 1); if (t % 100 === 0) for (const k in D.tr) { const v = D.tr[k]; D.tr[k] = Math.abs(v) <= .5 ? 0 : v - Math.sign(v) * .5; }
  for (const p of W.P) if (p.alive && p.ai >= 0 && (t / 10 + p.i * 5) % 10 === 0) mind(W, p);
}

// ---------- Computergegner ----------
// Reihenfolge wie TRAITS (persona.js): ausgewogen, angriffslustig, vorsichtig, Händlerin, Baumeister. truce/ally = Neigung, fear = ab welcher Übermacht sie Tribut zahlt, bold = ab welcher sie selbst droht, turn = ab welcher sie einen Vertrag bricht
export const SOUL = [{ truce: 0, ally: 0, fear: 1.7, bold: 2.2, turn: 2.8 }, { truce: -18, ally: -10, fear: 2.4, bold: 1.6, turn: 1.9 }, { truce: 12, ally: 8, fear: 1.4, bold: 9, turn: 99 }, { truce: 8, ally: 10, fear: 1.5, bold: 1.9, turn: 3.2 }, { truce: 14, ally: 4, fear: 1.5, bold: 9, turn: 99 }];
const soul = p => SOUL[p.trait] || SOUL[0], worth = (p, v) => (v ? Math.min(55, v[1] * COST[v[0]] / (10 + 6 * p.age)) : 0);
// So viele Waffenstillstände hält ein Computer höchstens zugleich, sonst schläft die Partie ein
const room = live => Math.max(1, (live.length - 1) >> 2);
// Nimmt der Computer pi das Angebot o an? → { ok, why: Grund der Absage }. Auch das Fenster fragt hier nach, um die Aussicht zu zeigen
export function judge(W, o, pi) {
  const B = W.P[pi], T = W.P[o.a].team, U = B.team, S = soul(B), mA = might(W, T), mB = might(W, U), k = (mA + 1) / (mB + 1), tr = trust(W, U, T), rep = repOf(W, T), n = o.ask, yes = { ok: true, why: '' }, no = why => ({ ok: false, why });
  if (n && B.res[n[0]] < n[1]) return no('dipCant'); if (o.k === 'aid') return B.res[n[0]] - n[1] >= 250 + 80 * B.age && (W.dip.ai['a' + pi] || 0) <= W.t ? yes : no('dipCant');
  if (rep < 30) return no('dipLiar');
  if (o.k === 'tribute') { const m = W.dip.n['t' + T + '.' + U] || 0; if (W.t < DIP.soon || mA < 10 + 6 * B.age || k < S.fear * (1 + m * .3)) return no('dipWeak'); return n[1] > B.res[n[0]] * .6 || worth(B, n) > 9 * Math.min(k, 3) ? no('dipDear') : yes; }      // jeder gezahlte Tribut macht den nächsten schwerer
  const live = teams(W), calmN = T => partners(W, T).filter(x => x[1].k === 'truce').length; if (o.k === 'truce' && calmN(U) >= room(live)) return no('dipFull'); const big = live.filter(X => X !== U && X !== T && W.war(U, X)).reduce((m, X) => Math.max(m, might(W, X)), 0), press = k > 1 ? Math.min(35, (k - 1) * 35) : -Math.min(40, (1 / k - 1) * 30), base = tr * .5 + (rep - 60) * .7 + (W.w3a ? pactLove(W, o.a, pi) : 0);
  if (o.k === 'truce') { const s = S.truce + base + press + (big > mB * 1.2 ? 12 : 0) - (live.length < 3 ? 15 : 0) + worth(B, o.pay) - worth(B, n) * 1.3; return s >= 15 ? yes : no(tr < -25 ? 'dipAngry' : k < .7 ? 'dipWeak' : n ? 'dipDear' : 'dipMore'); }
  const s = S.ally + base + tr * .1 + (big > mB * 1.2 ? 20 : 0) + (k >= .7 ? 10 : k < .4 ? -20 : 0) + (W.dip.n[pair(T, U)] ? 12 : 0); return s >= 20 ? yes : no(tr < -25 ? 'dipAngry' : k < .4 ? 'dipWeak' : 'dipTrust');
}
// Alle zehn Sekunden: helfen, bitten, verhandeln, drohen, kündigen, selten verraten
function mind(W, p) {
  const D = W.dip, t = W.t, i = p.i, T = p.team, M = D.ai, R = p.res, free = k => (M[k + i] || 0) <= t, wait = (k, n) => { M[k + i] = t + n + Math.floor(hash(t, i, 77) * n * .5); }, nag = q => q.ai >= 0 || (M['n' + q.i] || 0) <= t, ask = (q, a) => { if (!nag(q)) return false; const w = act(W, i, { ...a, to: q.i }); if (!w && q.ai < 0) M['n' + q.i] = t + 1800; return !w; }; if (t < 2 * MIN) return;
  const L = W.P.filter(q => q !== p && q.alive && W.ally(i, q.i));
  if (L.length && free('h') && (!p.hurt?.b || t - (p.hurt.t || 0) > 300)) for (const q of L) { let r = -1; for (let j = 0; j < 4; j++) if (R[j] > 900 + 250 * p.age && q.res[j] < 150 && (r < 0 || R[j] > R[r])) r = j; if (r >= 0) { wait('h', 1500); W.act(i, { c: 'give', to: q.i, r, n: Math.min(500, Math.floor(R[r] * .025) * 10) }); break; } }
  if (L.length && free('f') && t > DIP.soon) for (let r = 0; r < 4; r++) if (R[r] < 40 && (r < 3 || p.age > 0)) { const q = L.filter(q => q.res[r] > 600).sort((a, b) => b.res[r] - a.res[r] || a.i - b.i)[0]; if (q) { wait('f', 1800); ask(q, { k: 'aid', ask: [r, 150 + 50 * p.age] }); break; } }
  if (voice(W, T, i) !== p) return; const live = teams(W), S = soul(p), mine = might(W, T), rep = repOf(W, T), P = partners(W, T);
  // Wer gerade durch Handelsposten oder Himmelsbanner siegt, bekommt keinen Frieden mehr
  const near = U => (W.hold?.team === U && W.hold.t > 150) || W.B.some(b => b.t === 'wonder' && b.done && !b.dead && W.P[b.p].team === U && b.age > 150);
  for (const [U, r] of P) { const age = t - r.t0, q = voice(W, U); if (r.q) continue; if (!solid(W, r) && near(U)) { act(W, i, { k: 'end', to: q.i }); return; } if (r.k === 'ally' && repOf(W, U) < 25 && age > 2 * MIN) { act(W, i, { k: 'end', to: q.i }); return; }
    // Verrat: erst nach drei bzw. vier Minuten, nur mit gutem Ruf und noch ohne Bruch, nur bei klarer Übermacht und nur in jeder fünften Prüfung (alle 30 s)
    if (t % 300 < 100 && age > (r.k === 'ally' ? 4 : 3) * MIN && !(D.brk[T] | 0) && rep >= 55 && !solid(W, r)) { const m = might(W, U); if (mine > 12 && mine > (m + 2) * S.turn * (r.k === 'ally' ? 1.3 : 1) && trust(W, T, U) < 45 && hash(t, i, W.cfg.seed | 0, 5) < .2) { betray(W, i, U); return; } } }
  if (t < DIP.soon || !free('o') || D.off.some(o => o.a === i || o.b === i)) return; const war = live.filter(U => W.war(T, U)), F = war.map(U => ({ U, q: voice(W, U), m: might(W, U), tr: trust(W, T, U) })).filter(f => !near(f.U)); if (!F.length) return; const A = p.ad, met = U => Object.values(A?.known || {}).some(k => k[3] >= 0 && W.P[k[3]].team === U), top = F.reduce((a, b) => (b.m > a.m ? b : a)), peace = P.length;
  // Bündnis gegen einen Dritten, der beide überragt. Computer lassen untereinander immer jemanden ohne Bündnis übrig, damit nicht alles in zwei Lager zerfällt
  const twos = Object.values(D.r).filter(r => r.k === 'ally').length; if (live.length > 3 && !P.some(x => x[1].k === 'ally')) { const L = F.concat(P.map(([U]) => ({ U, q: voice(W, U), m: might(W, U), tr: trust(W, T, U) }))).filter(f => f.U !== top.U && f.tr > -15 && repOf(W, f.U) >= 50 && (f.q.ai < 0 || twos < (live.length - 2) >> 1) && !why(W, i, f.q.i, 'ally')).sort((a, b) => b.tr + b.m - a.tr - a.m || a.U - b.U); for (const f of L) if (top.m > 1.15 * Math.max(mine, f.m) && mine > 4 && hash(t, i, f.U) < .4 + S.ally * .015) { if (ask(f.q, { k: 'ally' })) { wait('o', 1500); return; } } }
  // Drohen: Tribut für Waffenstillstand, nur wen sie schon kennt und klar überragt
  if (S.bold < 9 && mine > 12) for (const f of F) if (mine > (f.m + 1) * S.bold && met(f.U) && live.length > 2 && peace < 1 && hash(t, i, f.U, 3) < .35) { const r = f.q.ai < 0 || f.q.res[2] > 200 ? 2 : 0; if (ask(f.q, { k: hash(t, i, 9) < .5 ? 'truce' : 'tribute', ask: [r, 100 + 100 * p.age] })) { wait('o', 1800); return; } }
  // Frieden suchen, wenn der Stärkste drückt. Einer bleibt immer Gegner, sonst schläft die Partie ein; gegen den letzten Gegner nur, wenn er ein Mensch ist
  if ((war.length > 1 || top.q.ai < 0) && P.filter(x => x[1].k === 'truce').length < room(live) && top.m > mine * (1.35 - S.truce * .012) && !why(W, i, top.q.i, 'truce') && hash(t, i, 11) < .5) {
    const o = { k: 'truce', a: i, b: top.q.i, pay: null, ask: null }, r = [2, 0, 1, 3].sort((x, y) => R[y] * COST[y] - R[x] * COST[x] || x - y)[0], most = Math.floor(R[r] * .06) * 10;      // höchstens 60 % des reichsten Vorrats, und nur, was den Stärkeren wohl umstimmt
    let n = 0, ok = judge(W, o, top.q.i).ok; while (!ok && (n += 50 + 25 * p.age) <= most) { o.pay = [r, n]; ok = judge(W, o, top.q.i).ok; } if (ok) ask(top.q, { k: 'truce', ...(o.pay ? { pay: o.pay } : {}) }); wait('o', ok ? 1500 : 600); }
}
