// Eigenheiten der Völker 54–60, die in der Simulation mitrechnen: Baray, Kaffee, Felsenhalle, Beute und Gestüt, Aufprall der Wagen und Vertragstafel, Fyrd und Burh, Pā und Haka, Karten und Feitoria. Ohne DOM, bitgleich, kein rnd (nur hash).
// sim.js ruft die Funktionen an festen Stellen auf (W.w3a = eines dieser Völker spielt mit oder eine ihrer Figuren steht auf der Karte, sonst läuft nichts davon). Daten und Texte: voelker_w3a.js, Bild: w3aview.js, Knöpfe: w3aui.js, Computer: w3aai.js
// Befehl { c: 'w3a', k: 'feld' u (Fyrdmänner werden Siedler) · 'speere' u (Siedler werden Fyrdmänner) · 'karte' u x y }
// Felder der Figuren: kaf = Kaffee bis · tgz = Königsthegn in der Nähe bis · hzg = zögert vor dem Haka bis · hzi = davor gefeit bis · hak = nächster Haka ab · kar = nächste Karte ab · lvy = darf wieder wechseln ab
// Am Gebäude: ba = 1 Feld am Baray · bsi = Siedler in der Burh · taf = geltende Verträge an der Tafel. Am Spieler: stu = Weiden am Gestüt. Am Stand: W.kas = gezeichnete Karten { p, x, y, r, t }
import { C, UNITS, FACTIONS } from './data.js'; import { dist, clamp } from './num.js'; import { shield } from './nation.js'; import { SEASON, DRY } from './season.js'; import { partners } from './diplo.js'; import { pike } from './arms.js';
const tags = u => UNITS[u.t].tags, walks = T => T[0] === 'inf' || T[0] === 'cav' || T[0] === 'worker', own = t => { const m = /^(?:f|sp)(\d+)/.exec(t); return m ? +m[1] : -1; }, uniqOf = (W, b) => (b.t === 'uniq' && b.p >= 0 ? FACTIONS[W.P[b.p].f].uniq : null);
export const isW3a = f => f > 53 && f < 61;
// FYRD: Takte zwischen zwei Wechseln, ab Zeitalter · HAKA: Mindestzahl Feinde, Tempo der Zögernden, danach so viele Takte gefeit · KARTE: höchstens so viele Karten zugleich · PAKT: Hethiter schließen leichter Verträge
export const FYRD = { rest: 100, age: 1 }, HAKA = { min: 3, sp: .45, wary: 150 }, KARTE = { max: 24 }, PAKT = 8, RAMM = { run: 4, daze: 6 };
// ---------- Anfang jedes Takts ----------
export function w3aStart(W) { if (W.w3a || W.t % 10 !== 1) return; if (!W.P.some(p => isW3a(p.f)) && !W.U.some(u => !u.dead && isW3a(own(u.t)))) return; W.w3a = 1; W.w2 = 1; if (W.t < 11) w3aSecond(W); }
// ---------- Tempo und Schlagfolge (jeden Takt aus _unit) ----------
export function w3aPace(W, u, d) {
  if (u.hzg > W.t) { u.cd = Math.max(u.cd, .3); u.sp *= HAKA.sp; } const a = d.art; if (!a) return;
  if (a.duo && u.hp < W.P[u.p].st[u.t].hp * .5) u.hs /= a.duo;
  if (a.haka && !(u.hak > W.t) && (W.t + u.id) % 5 === 0) haka(W, u, a.haka);
}
// Haka: genug Feinde in der Nähe, dann zögern sie. Geschütze, Schiffe und Flieger kümmert er nicht; wer ihn gerade erlebt hat, ist eine Weile gefeit
function haka(W, u, [r, last, rest]) { const L = []; W.near(u.x, u.y, r, v => { if (!v.dead && !v.in && !v.air && W.foe(u.p, v.p) && walks(tags(v)) && UNITS[v.t].atk && v.t !== 'worker' && !(v.hzi > W.t)) L.push(v); }); if (L.length < HAKA.min) return; u.hak = W.t + rest; for (const v of L) { v.hzg = W.t + last; v.hzi = W.t + last + HAKA.wary; } W.ev.push(['haka', u.id, L.length]); }
// ---------- Schaden ----------
export const w3aMettle = (W, u) => (u.tgz > W.t ? UNITS.sp58b.art.thegn[1] : 1);
export function w3aStrike(W, u, e, d, at) {
  const a = d.art; if (e.k !== 'u') return; if (a.shotel && W.P[e.p] && shield(e.t, W.P[e.p].f)) { at.atk *= a.shotel; at.k *= a.shotel; }
  if (a.ramm && (u.run || 0) > RAMM.run && !e.on && !(pike(e.t) && e.o?.k !== 'move')) {      // ein Speerträger, der nicht gerade marschiert, hält den Wagen auf
    const [r, dmg, push] = a.ramm, L = []; W.near(e.x, e.y, r, v => { if (!v.dead && !v.in && !v.on && !v.air && W.foe(u.p, v.p) && W.regOf(v) === W.regOf(e)) L.push(v); }); L.sort((a, b) => a.id - b.id); W.ev.push(['ramm', u.id, e.x, e.y]);
    for (const v of L) { const T = tags(v); if (T[0] !== 'siege' && T[0] !== 'ship' && !T.includes('ele') && !(T[0] === 'cav' && T.includes('heavy'))) { const x = v.x - u.x, y = v.y - u.y, l = Math.sqrt(x * x + y * y) || 1; W._shift(v, x / l * push, y / l * push, W.pt(v)); v.cd = Math.max(v.cd, RAMM.daze / 10); } if (v !== e) W._harm(v, dmg * at.k, u.p); }
  }
}
// Nach dem Treffer: Husaren plündern erlegte Siedler und Karren
export function w3aAfter(W, a, pi, e) { const q = a.art?.raub; if (!q || e.k !== 'u' || e.hp > 0 || !W.P[pi] || !W.foe(pi, e.p)) return; const T = tags(e); if (e.t !== 'worker' && T[0] !== 'trader' && T[0] !== 'wagon') return; const p = W.P[pi]; q.forEach((v, i) => { p.res[i] += v; p.sum.got[i] += v; }); p.rbt = (p.rbt || 0) + 1; W.ev.push(['raub', pi, e.x, e.y, q[0], q[2]]); }
// Gebäude: in Fels gehauen, aus Erde geschüttet, von Siedlern verteidigt. sg = Geschütz, Feuer oder Sprengung
export function w3aWall(W, b, a, sg) { const q = uniqOf(W, b); if (!q || !b.done) return 1; let k = 1; if (q.fels && (sg || a.rng)) k *= q.fels; if (q.pa && sg) k *= q.pa; if (q.burh && b.bsi) k /= 1 + Math.floor(b.bsi / q.burh[0]) * q.burh[1]; return k; }
export const burhShots = (W, b) => { const q = uniqOf(W, b); return q?.burh ? Math.floor(crew(W, b) / q.burh[0]) : 0; }, crew = (W, b) => { let n = 0; for (const i of b.inn) if (W.id.get(i)?.t === 'worker') n++; return n; };
// ---------- Wirtschaft ----------
export const field = (W, f) => (f.ba ? FACTIONS[W.P[f.p].f].uniq.baray?.[1] ?? 1 : 1) * (f.ba && W.jz?.s === DRY ? 1 / SEASON[DRY].crop : 1), brew = (W, u) => (u.kaf > W.t ? FACTIONS[W.P[u.p].f].mod.kaffee[1] : 1);
export const studOff = p => { const q = FACTIONS[p.f].uniq.stud; return q && p.stu ? 1 - Math.min(p.stu, q[2]) * q[1] : 1; };
export const staff = (W, p) => { const n = FACTIONS[p.f].uniq.feit; if (!n) return 0; let k = 0; for (const b of W.B) if (b.p === p.i && b.t === 'uniq' && b.done && !b.dead) k += n; return k; };
// Hethiter gelten als vertragstreu (judge in diplo.js)
export const pactLove = (W, a, b) => (FACTIONS[W.P[a].f].uniq.tafel || FACTIONS[W.P[b].f].uniq.tafel ? PAKT : 0);
// ---------- Einmal je Sekunde ----------
export function w3aSecond(W) {
  if (!W.w3a) return; const t = W.t, till = t + 13; for (const b of W.B) if (b.ba) b.ba = 0;
  for (const p of W.P) { const F = FACTIONS[p.f]; if (!isW3a(p.f) || !p.alive) continue; if (F.uniq.stud) p.stu = 0;
    if (F.mod.kaffee) for (const h of W.B) if (h.p === p.i && h.t === 'hall' && h.done && !h.dead) W.near(h.cx, h.cy, F.mod.kaffee[0], u => { if (u.p === p.i && u.t === 'worker') u.kaf = till; }); }
  const paid = new Set(); for (const b of W.B) {
    const q = uniqOf(W, b); if (!q || b.dead || !b.done || !isW3a(W.P[b.p].f)) continue; const p = W.P[b.p];
    if (q.baray) for (const f of W.B) if (f.t === 'farm' && f.p === b.p && !f.dead && dist(f.cx, f.cy, b.cx, b.cy) <= q.baray[0]) f.ba = 1;
    if (q.stud) { let n = 0; for (const f of W.B) if (f.t === 'pasture' && f.p === b.p && f.done && !f.dead && dist(f.cx, f.cy, b.cx, b.cy) <= q.stud[0]) n++; p.stu = Math.max(p.stu, Math.min(n, q.stud[2])); }
    if (q.burh) b.bsi = crew(W, b);
    if (q.tafel) { b.taf = 0; if (W.dip && !paid.has(p.i)) { paid.add(p.i); const L = partners(W, p.team).slice(0, q.tafel[1]); b.taf = L.length; const earn = (r, v) => { for (const i of [0, 2]) { r.res[i] += v; r.sum.got[i] += v; } }; if (L.length) earn(p, q.tafel[0] * L.length); for (const [T] of L) for (const r of W.P) if (r.team === T && r.alive) earn(r, q.tafel[0]); } }
  }
  for (const u of W.U) { const a = UNITS[u.t].art?.thegn; if (a && !u.dead && !u.in) W.near(u.x, u.y, a[0], v => { if (v.p === u.p && (v.t === 'sp58a' || v.t === 'f58')) v.tgz = till; }); }
  if (W.kas) { W.kas = W.kas.filter(k => k.t > t); if (!W.kas.length) W.kas = null; }
}
// ---------- Sicht: gezeichnete Karten decken für die ganze Partei auf (aus _fog) ----------
export const w3aFog = (W, T, see) => { for (const k of W.kas || []) if (k.t > W.t && W.kin(T, W.P[k.p].team)) see(Math.floor(k.x / C), Math.floor(k.y / C), Math.round(k.r / C)); };
// ---------- Befehle. Rückgabe: Grund oder null ----------
function become(W, u, t) { const st = W.P[u.p].st; W._drop(u); if (u.gr) W._leave(u); u.hp = Math.max(1, u.hp * st[t].hp / st[u.t].hp); u.t = t; u.o = null; u.q = []; u.mv = null; u.tgt = 0; u.act = 0; u.fm = 0; u.cn = 0; u.ga = 0; u.back = null; u.tor = 0; u.run = 0; u.cd = Math.max(u.cd, 1); u.st = 0; u.hx = u.x; u.hy = u.y; u.lvy = W.t + FYRD.rest; W.ev.push(['fyrd', u.id, u.p, t === 'worker' ? 0 : 1]); }
export function w3aAct(W, pi, a, mine) {
  const p = W.P[pi], t = W.t;
  if (a.k === 'feld' || a.k === 'speere') {
    const up = a.k === 'speere', L = mine.filter(u => !u.on && (up ? u.t === 'worker' : UNITS[u.t].art?.fyrd)); if (up && !FACTIONS[p.f].uniq.burh || !L.length) return 'no'; if (up && p.age < FYRD.age) return 'age'; const R = L.filter(u => !(u.lvy > t)); if (!R.length) return 'w3aWait'; const c = [0, UNITS.sp58a.art.fyrd, 0, 0]; let n = 0;
    for (const u of R) { if (up) { if (!W.can(p, c)) break; W._pay(p, c); } become(W, u, up ? 'sp58a' : 'worker'); n++; } return n ? null : 'poor';
  }
  if (a.k === 'karte') { const x = clamp(+a.x || 0, 0, W.N * C - .1), y = clamp(+a.y || 0, 0, W.N * C - .1), L = mine.filter(u => UNITS[u.t].art?.karte); if (!L.length) return 'no'; const u = L.find(u => !(u.kar > t)); if (!u) return 'w3aWait'; const [r, last, cd] = UNITS[u.t].art.karte; u.kar = t + cd; (W.kas ||= []).push({ p: pi, x, y, r, t: t + last }); if (W.kas.length > KARTE.max) W.kas.shift(); W._fog(pi); W.ev.push(['karte', pi, u.id, x, y, r]); return null; }
  return 'no';
}
// ---------- Prüfsumme und Speichern (Felder an Figuren, Gebäuden und Spielern stehen ohnehin im Spielstand) ----------
export const w3aSum = (W, m) => { if (!W.w3a) return; for (const u of W.U) m((u.hzg || 0) + (u.hzi || 0) * 3 + (u.hak || 0) * 5 + (u.kar || 0) * 7 + (u.lvy || 0) * 11 + (u.tgz || 0) * 13 + (u.kaf || 0) * 17); for (const b of W.B) if (b.ba || b.bsi || b.taf) m((b.ba || 0) + (b.bsi || 0) * 3 + (b.taf || 0) * 5); for (const p of W.P) m((p.stu || 0) + (p.rbt || 0) * 3); for (const k of W.kas || []) m(k.x + k.y * 3 + k.t); };
export const w3aSave = W => (W.w3a ? { w3a: W.kas ? { kas: W.kas } : {} } : {}), w3aLoad = (W, s) => { if (!s.w3a) return; W.w3a = W.w2 = 1; W.kas = s.w3a.kas || null; };
