// Ereignisse. Vier Arten:
//  work   – Gelegenheit: hinlaufen und anpacken, bis der Balken leer ist (sonst geht sie vorbei)
//  threat – Gefahr: wie work, aber wer zu langsam ist, verliert etwas. Wachen helfen von selbst.
//  choice – Entscheidung: alle stimmen ab, ohne Stimme gilt die letzte Option. c = Preis als Vielfaches von „40 Sekunden Ernte“
//  buff   – Wetter und Natur: wirkt eine Weile von selbst
// hp = Arbeit bei einem Spieler, sec = Zeit. Alle Wirkungen stehen in win/fail/choose/start.
export const EV = {
  // Steinzeit
  mammoth: { age: [0], t: 'work', hp: 40, sec: 30 }, meteor: { age: [0], t: 'work', hp: 44, sec: 34 }, salmon: { age: [0], t: 'work', hp: 30, sec: 24 },
  wanderers: { age: [0], t: 'choice', o: { take: { c: { food: .8 } }, tales: {}, bye: {} } },
  storm: { age: [0], t: 'buff', sec: 28 }, bloom: { age: [0], t: 'buff', sec: 45 },
  // Antike
  games: { age: [1], t: 'work', hp: 50, sec: 32 }, treasure: { age: [1], t: 'work', hp: 36, sec: 26 }, quake: { age: [1], t: 'threat', hp: 46, sec: 32 },
  drought: { age: [1], t: 'threat', hp: 48, sec: 34 },
  caravan: { age: [1, 2], t: 'choice', o: { stone: { c: { food: 1.2 } }, know: { c: { wood: 1.2 } }, bye: {} } },
  oracle: { age: [1], t: 'choice', o: { ask: { c: { food: 1 } }, omen: {} } }, sage: { age: [1], t: 'choice', o: { host: { c: { food: .9 } }, debate: {} } },
  rain: { age: [1, 2], t: 'buff', sec: 45 },
  // Mittelalter
  fair: { age: [2], t: 'work', hp: 54, sec: 34 }, blaze: { age: [2], t: 'threat', hp: 46, sec: 24 }, rats: { age: [2], t: 'threat', hp: 44, sec: 28 },
  taxes: { age: [2], t: 'choice', o: { pay: { c: { wood: 1, stone: 1 } }, refuse: {} } }, minstrel: { age: [2], t: 'choice', o: { sing: {}, learn: {} } },
  snow: { age: [2], t: 'buff', sec: 35 }, moon: { age: [2], t: 'buff', sec: 45 },
  // überall
  aurora: { age: [0, 1, 2], t: 'buff', sec: 40 },
};
export const AGE_EV = [0, 1, 2].map(a => Object.keys(EV).filter(k => EV[k].age.includes(a)));
export const THREAT = Object.keys(EV).filter(k => EV[k].t === 'threat');
// Wirkung auf Aufgaben, solange sie läuft.
export const BUFF = { storm: { food: .7, wood: 1.6 }, bloom: { food: 2.2 }, drought: { food: .4 }, rain: { food: 1.7 }, snow: { food: .5, wood: 1.3, know: 1.5 }, moon: { food: 2, guard: .7 }, aurora: { know: 2.2 }, inspired: { all: 1.3, know: 2 }, gloom: { all: .75 } };
export const opts = (S, k) => Object.keys(EV[k]?.o || {});

export function start(S, k) { if (EV[k].t === 'buff') S.buff[k] = EV[k].sec; if (k === 'drought') S.buff.drought = 65; }
const K = [14, 90, 420];                                     // Grundwert für Wissen je Zeitalter
// Belohnung (Rückgabe = Summe der Vorräte für die Meldung)
export function win(S, k, n, A) {
  const m = 1 + .25 * (n - 1), kn = v => { S.res.know += v * K[S.age] * m; };
  switch (k) {
    case 'mammoth': { const v = A.loot(S, 50, true) * 2.6 * m; S.res.food += v; kn(.5); return v; }
    case 'salmon': { const v = A.loot(S, 45, true) * 2 * m; S.res.food += v; return v; }
    case 'meteor': { const v = A.loot(S, 45, true) * 2 * m; S.res.stone += v; kn(1.4); return v; }
    case 'games': S.fest = Math.max(S.fest, 35); kn(1); return A.loot(S, 20 * m);
    case 'treasure': return A.loot(S, 70 * m);
    case 'quake': { const v = A.loot(S, 45, true) * 2.2 * m; S.res.stone += v; return v; }
    case 'drought': delete S.buff.drought; S.buff.rain = 50; return A.loot(S, 18 * m);
    case 'fair': S.fest = Math.max(S.fest, 35); S.res.tools += 40 * m; return A.loot(S, 40 * m);
    case 'blaze': A.addFolk(S, 2); return A.loot(S, 15 * m);
    case 'rats': S.res.bread += 90 * m; return A.loot(S, 20 * m);
  } return 0;
}
// Verlust bei verpasster Gefahr (Rückgabe = verlorene Vorräte). Nie mehr als ein Viertel. Überfälle stehen in raid.js.
export function fail(S, k, A) {
  let t = 0; const cut = (f, ...rs) => { for (const r of rs) { const v = S.res[r] * f; S.res[r] -= v; t += v; } };
  switch (k) {
    case 'quake': cut(.1, 'wood', 'stone'); for (const b of S.b) if (!b.d) b.hp = Math.max(1, b.hp - A.maxHp(S, b) * .45); if (S.mon.paid && !S.mon.done) S.mon.work *= .85; break;
    case 'drought': S.buff.drought = 40; cut(.15, 'food'); break;
    case 'blaze': { cut(.1, 'wood'); const b = S.b.find(b => b.id === S.burn) || S.b.find(b => b.t === 'home' && !b.d); if (b) { b.d = 1; b.hp = 0; S.bv++; A.fit(S); A.log(S, 'ruin', '', b.t + '.' + S.age, b.id); } break; }
    case 'rats': cut(.25, 'food', 'flour', 'bread'); break;
  } return t;
}
// Entscheidung ausführen; n = „40 Sekunden Ernte“. Rückgabe = Ergebnis-Id für die Meldung (kann von der Wahl abweichen)
export function choose(S, k, x, n, rnd, A) {
  const c = EV[k].o[x]?.c; if (c) { for (const r in c) if (S.res[r] < Math.ceil(n * c[r])) return EV[k].o.bye ? 'bye' : 'poor'; for (const r in c) S.res[r] -= Math.ceil(n * c[r]); }
  const kn = v => { S.res.know += v * K[S.age]; };
  switch (k + '.' + x) {
    case 'wanderers.take': A.addFolk(S, 3); break;
    case 'wanderers.tales': kn(1.2); break;
    case 'caravan.stone': S.res.stone += n * 1.9; break;
    case 'caravan.know': kn(2.2); break;
    case 'oracle.ask': if (rnd() < .65) { S.buff.inspired = 60; kn(2); return 'good'; } S.buff.gloom = 25; return 'bad';
    case 'oracle.omen': kn(.6); break;
    case 'sage.host': S.buff.inspired = 70; break;
    case 'sage.debate': kn(1.3); break;
    case 'taxes.pay': S.raidT += 150; S.buff.inspired = 30; break;
    case 'taxes.refuse': return rnd() < .5 ? 'siege' : 'luck';
    case 'minstrel.sing': S.fest = Math.max(S.fest, 35); break;
    case 'minstrel.learn': kn(1.6); break;
  } return x;
}
