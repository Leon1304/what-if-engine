// Brücken bleiben stehen, solange ein Stück davon im Bild liegt: Kamera rundherum fahren, nah und fern, jede Kartenbrücke. node tools/bruecken.mjs [Ordner] → BRÜCKEN OK
import fs from 'node:fs'; import { serve, browser, hush, watch } from './lib.mjs'; import { MAPS } from '../js/data.js';
const dir = process.argv[2] || '', S = await serve(), br = await browser(), errs = []; let bad = 0, all = 0; if (dir) fs.mkdirSync(dir, { recursive: true });
const ctx = await br.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 }); await hush(ctx); const p = await ctx.newPage(); watch(p, errs);
await p.goto(S.url + '?lang=de'); await p.waitForFunction(() => document.getElementById('load').hidden && window.__app?.menu, null, { timeout: 180000 });
for (const [m, M] of MAPS.entries()) {
  if (process.env.KARTE && !process.env.KARTE.split(',').includes(M.k)) continue;
  await p.evaluate(m => __app.begin({ seed: 7, map: m, size: 1, look: 0, start: 2, age: 0, events: 0, loot: 0, reveal: true, relief: 0, day: 0, players: [0, 3].map((f, i) => ({ name: 'P' + i, f, team: i, color: i, ai: -1 })) }, 0), m);
  await p.waitForFunction(() => window.__app?.s && document.getElementById('load').hidden, null, { timeout: 180000 });
  const R = await p.evaluate(async () => {
    const A = __app, W = A.s.W, v = A.view, { C } = await import('./js/data.js'), L = W.B.filter(b => b.t === 'bridge' && b.p === -1), o = { n: L.length, tests: 0, miss: [], unseen: 0, long: Math.max(0, ...L.map(b => Math.max(b.w, b.h))) }; if (!L.length) return o;
    A.s.paused = true; const raf = () => new Promise(r => requestAnimationFrame(r));
    // einmal ansehen, dann im Nebel: bekannt bleiben sie
    const drawn = new Set(), org = v._bridge.bind(v); v._bridge = (b, ...a) => { drawn.add(b.id); org(b, ...a); };
    v.tick(false); for (const b of L) if (!v.bs.has(b.id)) o.unseen++;
    W.vis[A.me].fill(2); v.tick(false); W.vis[A.me].fill(1);
    const inView = b => { for (let j = 0; j <= b.h; j++) for (let i = 0; i <= b.w; i++) { const x = (b.x + i) * C, z = (b.y + j) * C, [sx, sy] = v.screen(x, .4, z); if (sx > 2 && sy > 2 && sx < v.w - 2 && sy < v.hh - 2) return true; } return false; };
    for (const b of L) for (const z of [16, 34, 60]) for (let a = 0; a < 8; a++) for (const f of [.3, .5, .65, .8, 1]) { const dx = [1, 1, 0, -1, -1, -1, 0, 1][a], dy = [0, 1, 1, 1, 0, -1, -1, -1][a], R = z * 1.1 + Math.max(b.w, b.h) * C * .5; v.zoom = z; v.tx = b.cx + dx * R * f; v.tz = b.cy + dy * R * f; drawn.clear(); v.frame(.001, 0); if (!inView(b)) continue; o.tests++; if (!drawn.has(b.id)) o.miss.push([b.id, z, dx, dy, f, v.tx, v.tz]); }
    void raf; return o;
  });
  all += R.tests; if (R.n) { const ok = !R.miss.length && !R.unseen; if (!ok) bad++; console.log(`${ok ? 'ok ' : 'FEHLER'} ${M.n[0]}: ${R.n} Brücken (bis ${R.long} Felder), ${R.tests} Blickwinkel, ${R.miss.length} verschwunden, ${R.unseen} erkundet, aber unsichtbar`); }
  if (dir && (R.miss.length || process.env.BILD) && R.n) { await p.evaluate(q => { const v = __app.view, b = __app.s.W.B.find(b => b.t === 'bridge' && b.p === -1); __app.s.W.vis[__app.me].fill(2); if (q) { v.zoom = q[1]; v.tx = q[5]; v.tz = q[6]; } else { v.zoom = 22; v.tx = b.cx; v.tz = b.cy; } }, process.env.SICHT ? JSON.parse(process.env.SICHT) : R.miss[0] || null); await p.waitForTimeout(700); await p.screenshot({ path: `${dir}/${M.k}.png` }); if (R.miss[0]) console.log('   Blick', JSON.stringify(R.miss[0])); }
}
await br.close(); S.close(); if (errs.length) { bad++; console.log(errs.slice(0, 4).join('\n')); } if (!all) bad++;
console.log(bad ? 'BRÜCKEN FEHLER' : 'BRÜCKEN OK'); process.exit(bad ? 1 : 0);
