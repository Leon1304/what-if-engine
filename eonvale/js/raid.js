// Überfälle: Vorwarnung → Angreifer laufen vom Rand zu einem Gebäude → Krieger, Bogenschützen, Türme und Spieler wehren ab → Sieg oder Abzug mit Beute.
// Läuft nur beim Host; Positionen und Leben stehen im Spielstand (S.raid) und gehen so an alle Gäste.
import { MAP, cellOf, center, field, down, cells, mid, dims, C, W } from './grid.js';
// hp/dps je Angreifer, sp = Tempo, at = mögliche Einfallstore (Zellen)
export const RAID = {
  wolves:  { age: 0, n: 3, hp: 18, dps: 1.8, sp: 2.3, at: [[4, 6], [8, 2]] },
  tribe:   { age: 0, n: 3, hp: 30, dps: 2.6, sp: 1.5, at: [[0, 12], [15, 0]] },
  pirates: { age: 1, n: 4, hp: 115, dps: 8, sp: 1.6, at: [[19, 21]] },
  horde:   { age: 1, n: 5, hp: 95, dps: 8, sp: 2.4, at: [[0, 12], [15, 0]] },
  knights: { age: 2, n: 5, hp: 620, dps: 34, sp: 1.4, at: [[0, 12], [15, 0], [16, 22]], ram: true },
  dragon:  { age: 2, n: 1, hp: 4200, dps: 95, sp: 3.4, at: [[15, 0]], fly: true },
};
export const SOLDIER = { guard: { hp: [24, 52, 120], dps: [2.1, 4.6, 12], range: .9, sp: 2.2 }, archer: { hp: [13, 28, 60], dps: [1.5, 3.4, 9], range: 5.5, sp: 2 } };
export const TOWER = { dps: [1.4, 3.6, 9], range: 7.5 }, HERO = [.55, 1.5, 4.2], WOUND = 45, WARN = 35, BARE = .55;     // BARE: Kampfkraft ohne Waffe
export const maxHp = (S, b) => [80, 125, 180][b.l - 1] * [1, 2.4, 6.5][S.age] * (b.t === 'tower' ? 1.6 : 1);
const F = new WeakMap();                                     // Entfernungsfelder je Ziel, bis sich die Bebauung ändert
function fieldTo(S, b) { let m = F.get(S); if (!m || m.v !== S.bv) F.set(S, m = { v: S.bv, f: new Map() }); const k = b ? b.id : -1; if (!m.f.has(k)) m.f.set(k, field(S, b ? cells(b) : [cellOf(...MAP.plaza)])); return m.f.get(k); }
const dBox = (b, x, z) => { const [cx, cz] = mid(b), [w, h] = dims(b.t, b.r); return Math.hypot(Math.max(0, Math.abs(x - cx) - w * C / 2 + .35), Math.max(0, Math.abs(z - cz) - h * C / 2 + .35)); };
const alive = S => S.b.filter(b => !b.d && !(b.c && !b.c.up));

export function startRaid(S, k, rnd, A, warn) {
  const R = RAID[k]; const at = R.at[Math.floor(rnd() * R.at.length)]; S.raid = { k, warn: warn ?? WARN + 8 * (S.eff.scout || 0), at, t: 0, u: [], a: [], lost: 0, steal: 0, n: 0, hurt: 0 }; S.raidN = Math.min(S.raidN + 1, 2 + Math.floor(S.pop / [4, 7, 13][S.age])); A.log(S, 'warn', '', k, S.raid.warn);
}
function spawn(S, rnd, A) {
  const r = S.raid, R = RAID[r.k], on = Math.max(1, A.online(S).length), n = R.fly ? 1 : R.n + Math.floor((S.raidN - 1) * .5) + (on - 1), [x, z] = center(...r.at), up = 1 + .08 * (S.raidN - 1) + (R.fly ? .4 * (on - 1) : 0);
  for (let i = 0; i < Math.min(n, 14); i++) { const ram = R.ram && i === 0 ? 1 : 0; r.u.push({ i, x: x + (rnd() - .5) * 2.4, z: z + (rnd() - .5) * 2.4, h: 1, m: R.hp * up * (ram ? 1.8 : 1), g: 0, r: ram }); } r.n = r.u.length; A.log(S, 'raid', '', r.k, r.n);
}
const target = (S, u, k) => { let b = null, bd = 1e9; for (const x of alive(S)) { const [cx, cz] = mid(x), d = Math.hypot(cx - u.x, cz - u.z) * (k === 'wolves' && x.t === 'food' ? .4 : 1) * (x.t === 'tower' ? 1.3 : 1) + (u.i * 7 + x.id * 13) % 5; if (d < bd) { bd = d; b = x; } } return b; };
function walk(S, u, D, v, fly, b) { let gx, gz; if (fly && b) [gx, gz] = mid(b); else { const c = cellOf(u.x, u.z), n = down(D, ...c); if (!n) return false; [gx, gz] = center(...n); gx += Math.sin(u.i * 2.4) * .4; gz += Math.cos(u.i * 1.7) * .4; } const dx = gx - u.x, dz = gz - u.z, d = Math.hypot(dx, dz) || 1; u.x += dx / d * Math.min(v, d); u.z += dz / d * Math.min(v, d); return true; }
function go(u, t, v) { const dx = t.x - u.x, dz = t.z - u.z, d = Math.hypot(dx, dz) || 1; u.x += dx / d * Math.min(v, d); u.z += dz / d * Math.min(v, d); }

// Ein Schritt (dt ≤ .25). hero = Schlagkraft der mitkämpfenden Spieler. Gibt true zurück, wenn der Überfall vorbei ist.
export function raidStep(S, dt, rnd, A, hero) {
  const r = S.raid, R = RAID[r.k]; if (r.warn > 0) { if ((r.warn -= dt) <= 0) { r.warn = 0; spawn(S, rnd, A); } return false; } r.t += dt;
  // Truppe abgleichen: wer Krieger oder Bogenschütze ist (auch neu eingeteilt), kämpft mit; Verwundete fallen aus
  const fit = new Map(S.folk.filter(f => SOLDIER[f.j] && !f.w).map(f => [f.i, f])); r.a = r.a.filter(a => fit.has(a.i) && fit.get(a.i).j === a.j); const have = new Set(r.a.map(a => a.i)), tw = alive(S).filter(b => b.t === 'tower');
  for (const [i, f] of fit) if (!have.has(i)) { const p = tw.length ? mid(tw[i % tw.length]) : MAP.plaza, w = i * 2.4; r.a.push({ i, j: f.j, x: p[0] + Math.cos(w) * 1.9, z: p[1] + Math.sin(w) * 1.9, h: 1 }); }
  const bonus = A.mult(S, 'guard') * (1 + .3 * S.paths.filter(p => p === 'war').length), hit = (u, v) => { u.h -= v / u.m; };
  const nearest = (o, L, max) => { let b = null, bd = max; for (const u of L) { const d = Math.hypot(u.x - o.x, u.z - o.z); if (d < bd) { bd = d; b = u; } } return [b, bd]; };
  for (const a of r.a) { const s = SOLDIER[a.j], [u, d] = nearest(a, r.u, 60); if (!u) continue; const far = R.fly && a.j === 'guard' ? 2.2 : s.range; if (d > far) { if (r.t > 1 || d < 9) go(a, u, s.sp * dt); a.g = 0; } else { a.g = 1; hit(u, s.dps[S.age] * bonus * (fit.get(a.i).a ? 1 : BARE) * (A.skilled(S, fit.get(a.i), a.j) ? 1.5 : 1) * (R.fly && a.j === 'archer' ? 1.5 : 1) * dt); } }
  for (const b of tw) { const [x, z] = mid(b), [u] = nearest({ x, z }, r.u, TOWER.range); if (u) hit(u, TOWER.dps[S.age] * b.l * bonus * dt); }
  if (hero > 0) { const u = r.u.reduce((m, u) => (!m || u.h * u.m < m.h * m.m ? u : m), null); if (u) hit(u, hero * dt); }
  r.u = r.u.filter(u => u.h > 0); const out = 1 + S.age;
  for (const u of r.u) {
    const [a, d] = nearest(u, r.a, R.fly ? 3 : 1.7); if (a && !u.r) { if (d > .9 && !R.fly) go(u, a, R.sp * dt); else { u.g = 2; a.h -= R.dps * dt / SOLDIER[a.j].hp[S.age] / (fit.get(a.i)?.a ? 1 : .75) * (R.fly ? .6 : 1); if (a.h <= 0) { const f = fit.get(a.i); f.w = WOUND; r.hurt++; } } continue; }
    const b = target(S, u, r.k); if (b) {
      if (dBox(b, u.x, u.z) > (R.fly ? .4 : .75)) { u.g = 0; walk(S, u, fieldTo(S, b), R.sp * (u.r ? .7 : 1) * dt, R.fly, b); } else { u.g = 1; b.hp -= R.dps * (u.r ? 2.6 : 1) * dt; if (b.hp <= 0) { b.hp = 0; b.d = 1; delete b.c; delete b.o; delete b.i; r.lost++; S.bv++; A.fit(S); A.log(S, 'ruin', '', b.t + '.' + S.age, b.id); } } }
    else if (Math.hypot(u.x - MAP.plaza[0], u.z - MAP.plaza[1]) > 2) { u.g = 0; walk(S, u, fieldTo(S, null), R.sp * dt, false); } else { u.g = 1; for (const x of ['food', 'wood']) { const v = S.res[x] * .006 * dt; S.res[x] -= v; r.steal += v; } }
  }
  r.a = r.a.filter(a => a.h > 0); if (r.hurt) A.count(S);
  return !r.u.length || r.t > 80 || r.lost >= out;
}
