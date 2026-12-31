// Belagerungsgerät steht ruhig: dreht sich in der Aufstellung nicht hin und her, auch im Gedränge, auf echtem Gelände und nach einem Schuss. node bannermark/tools/geraet.mjs → GERAET OK
import { World, HZ } from '../js/sim.js'; import { C, UNITS } from '../js/data.js'; import { kurs, HALT } from '../js/kurs.js';
let bad = 0; const ok = (n, v, ...a) => { if (!v) bad++; console.log(v ? 'ok  ' : 'FEHLER', n, ...a); }, wrap = d => d - Math.round(d / 6.2832) * 6.2832;
// Wenden stehender Geräte (Blick wie im Bild, view.js), 12 Partien zu 25 s nach 100 s Anmarsch
let turns = 0, all = 0;
for (let seed = 1; seed <= 12; seed++) {
  const W = new World({ seed, map: seed % 6, size: 1, start: 2, reveal: true, events: 0, age: 5, hero: 0, players: [0, 1].map(i => ({ f: i, team: i, color: i, ai: -1 })) }), b = W.P[0].base, e = W.P[1].base, k = .3 + (seed % 4) * .1;
  const T = [...Array(14).fill('sword'), ...Array(10).fill('archer'), ...Array(4).fill('rider'), 'cat', 'cat', 'cat', 'can', 'can', 'treb', 'ram', 'ram'], L = T.map((t, i) => W._spawn(t, 0, (b[0] + 5 + i % 6) * C, (b[1] + 5 + (i / 6 | 0)) * C));
  W.act(0, { c: 'move', u: L.map(u => u.id), x: (b[0] + (e[0] - b[0]) * k) * C, y: (b[1] + (e[1] - b[1]) * k) * C, f: seed % 11 }); for (let i = 0; i < 100 * HZ; i++) W.tick();
  const S = L.filter(u => !u.dead && UNITS[u.t].tags.includes('siege')).map(u => ({ u, x: u.x, y: u.y, a: Math.atan2(u.vx, u.vy), dir: 0, acc: 0 })); all += S.length;
  for (let i = 0; i < 25 * HZ; i++) { W.tick(); for (const v of S) { const u = v.u; if (u.dead) continue; v.px = v.x; v.py = v.y; v.x = u.x; v.y = u.y; const d = wrap(kurs(v, u, W.t, 1 / HZ, HZ) - v.a) * .34; v.a += d; if (Math.abs(d) > .004) { const g = Math.sign(d); if (g !== v.dir) { if (v.acc > .15 && !u.o) turns++; v.acc = 0; v.dir = g; } v.acc += Math.abs(d); } } }
}
ok('stehende Geräte wenden kaum', turns <= 8, turns, 'Wenden bei', all, 'Geräten');
// Zurechtrücken dreht nicht, der Marsch schon, nach dem Schuss bleibt das Rohr kurz auf dem Ziel
{ const u = { x: 10, y: 10, hx: 10, hy: 10, vx: 1, vy: 0, fx: 0, fy: 1, act: 0, o: null }, v = { x: 10, y: 10, px: 10, py: 10, a: 0 }; let far = 0; for (let t = 0; t < 60; t++) { const s = t % 10 < 5 ? .12 : -.12; v.px = v.x; v.x += s; u.x = v.x; far = Math.max(far, Math.abs(wrap(kurs(v, u, t, .1, 10)))); } ok('Zurechtrücken dreht nicht', far < .01, far);
  u.act = 2; const z = kurs(v, u, 100, .1, 10); v.a = z; u.act = 0; v.px = v.x; ok('Rohr bleibt nach dem Schuss auf dem Ziel', kurs(v, u, 100 + HALT - 1, .1, 10) === z && Math.abs(kurs(v, u, 100 + HALT + 1, .1, 10)) < .01);
  u.o = { k: 'move' }; let a = 0; for (let t = 200; t < 230; t++) { v.px = v.x; v.x += .1; u.x = v.x; a = kurs(v, u, t, .1, 10); } ok('auf dem Marsch schaut es in Fahrtrichtung', Math.abs(a - Math.PI / 2) < .05, a.toFixed(2)); }
console.log(bad ? 'GERAET FEHLER' : 'GERAET OK'); process.exit(bad ? 1 : 0);
