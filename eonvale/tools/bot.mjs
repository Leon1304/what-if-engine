// Bot-Partie fürs Balancing: spielt mit n Spielern bis zum Ende und meldet die Dauer je Zeitalter.
//   node eonvale/tools/bot.mjs [spieler=1] [schläge/s=3]
import * as X from '../js/sim.js';
export function play(n = 1, cps = 3, seed = 7, maxT = 3 * 3600, hook) {
  let s = seed; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const S = X.create('BBBBB', 0), ids = Array.from({ length: n }, (_, i) => 'player' + i), paths = ['trade', 'lore', 'war'], marks = [];
  ids.forEach((id, i) => X.join(S, id, { name: 'P' + i, role: X.ROLES[i % 3] }));
  const A = (i, a) => X.act(S, ids[i % n], a, rnd);
  let age = 0, stuck = 0;
  while (!S.over && S.time < maxT) {
    X.tick(S, 1, true, rnd); S.last += 1000;
    if (S.age !== age) { marks.push(S.time); age = S.age; }
    if (S.vote) { ids.forEach((_, i) => A(i, { t: 'vote', x: paths[(S.age + seed) % 3] })); continue; }
    // Ziele: was fehlt gerade am meisten?
    const want = {}; const add = c => { for (const r in c || {}) want[r] = (want[r] || 0) + c[r]; };
    if (!S.mon.paid && !S.mon.done) add(X.monStage(S).cost);
    const t = Object.keys(X.TECH).filter(k => X.TECH[k].age <= S.age && !S.tech.includes(k)).sort((a, b) => X.TECH[a].cost - X.TECH[b].cost)[0]; if (t) add({ know: X.techCost(S, t) });
    if (S.fire < 45) A(0, { t: 'fire' });
    if (t && S.res.know >= X.techCost(S, t)) A(0, { t: 'tech', id: t });
    // bauen: Wohnraum, wenn voll; sonst das billigste mit Arbeitern
    const cheap = Object.keys(X.BLD).filter(b => X.cost(S, b) && X.BLD[b].from <= S.age && S.bld[b] < X.BLD[b].max);
    const full = S.pop >= X.housing(S) - 1, jobsFull = S.age && X.free(S) > 0;
    const order = [...(S.age === 2 ? ['mill', 'bakery', 'mine', 'smith'].filter(b => !S.bld[b]) : []), ...(S.age === 1 && !S.bld.know ? ['know'] : []), ...(full ? ['home'] : []), ...(jobsFull || !S.age ? cheap.filter(b => b !== 'home').sort((a, b) => S.bld[a] - S.bld[b]) : [])];
    const b = order.find(b => cheap.includes(b)); if (b) { if (X.canPay(S, X.cost(S, b))) A(1, { t: 'build', b }); else if (S.time % 3 < 2) add(X.cost(S, b)); }
    if (S.pop < X.housing(S)) add({ [X.popRes(S)]: X.popCost(S) });
    if (!S.mon.paid && !S.mon.done && X.canPay(S, X.monStage(S).cost)) A(0, { t: 'pay' });
    if (S.age && S.festCd <= 0 && X.canPay(S, X.festCost(S))) A(0, { t: 'fest' });
    if (S.fest > 0) for (let i = 1; i < n; i++) A(i, { t: 'fest' });
    for (const p of new Set(S.paths)) if (!S.cd[p]) A(0, { t: 'power', p });
    if (X.leapReady(S)) A(0, { t: 'leap' });
    for (let i = 0; i < n; i++) {
      let node = 'food';
      if (S.ev) node = 'event'; else if (S.mon.paid && !S.mon.done) node = 'monument';
      else { let best = -1; for (const r in want) { const lack = (want[r] - S.res[r]) / want[r]; if (lack > best) { best = lack; node = Object.keys(X.NODE_RES).find(k => X.NODE_RES[k] === r); } } }
      const r = A(i, { t: 'hit', node, n: cps }); if (!r.ok && r.why === 'input') A(i, { t: 'hit', node: node === 'smith' ? 'mine' : node === 'bakery' ? 'mill' : 'food', n: cps });
    }
    hook?.(S); if (S.time - (marks.at(-1) || 0) > 3600) { stuck = 1; break; }
  }
  marks.push(S.time); return { S, marks, stuck };
}
if (import.meta.url === 'file://' + process.argv[1]) {
  const f = t => `${Math.floor(t / 60)}:${String(Math.round(t % 60)).padStart(2, '0')}`;
  for (const [n, c] of process.argv[2] ? [[+process.argv[2], +process.argv[3] || 3]] : [[1, 1], [1, 3], [1, 6], [2, 3], [4, 3]]) {
    const { S, marks, stuck } = play(n, c); console.log(`${n} Spieler, ${c} Schläge/s: ` + marks.map((m, i) => `Zeitalter ${i + 1} ${f(m - (marks[i - 1] || 0))}`).join(' · ') + ` · gesamt ${f(S.time)} · Einwohner ${S.pop}${stuck ? ' · HÄNGT ' + JSON.stringify({ age: S.age, res: S.res, mon: S.mon, bld: S.bld, tech: S.tech.length }) : ''}`);
  }
}
