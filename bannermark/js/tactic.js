// Taktik im Gefecht: Wer greift wen an, wer eilt zu Hilfe, was bringt es, eine Stellung zu halten. Läuft im Gleichschritt auf allen Rechnern (kein Math.random, sin, cos, pow).
// Gemessen (neue gegen alte Zielwahl, gleiche Heere): Schützen verteilen sich auf mehrere Ziele, sobald die nächsten Schüsse für eines reichen, und alle nehmen lieber Angeschlagene.
// Nahkämpfer bewusst nicht aufteilen: Das verzettelt ihren Schaden und verliert klar gegen „alle auf den Nächsten“
import { UNITS } from './data.js'; import { dist } from './num.js';
export const TAK = { fern: 2.5, wund: 1, ruf: [16, 10], weit: [9, 5], dauer: 80, fest: .85, ruhe: 30 };      // fern = Zuschlag für schon genug beschossene Ziele, wund = Abzug unter halbem Leben, ruf = so weit hört man Angriffe [angriffslustig, verteidigen], weit = so viel weiter ziehen Alarmierte, dauer/ruhe in Takten
// e.nd = Schaden der nächsten Schüsse auf e, jeden Takt neu aus den Zielen der Schützen
const add = (W, u, e, n) => { if (e?.k === 'u' && UNITS[u.t].rng) e.nd += n * W.P[u.p].st[u.t].atk; };
export function count(W) { for (const u of W.U) u.nd = 0; for (const u of W.U) { if (u.dead || u.in) continue; const i = u.o?.k === 'atk' ? u.o.id : u.tgt; if (i) add(W, u, W.id.get(i), 1); } }
export const retarget = (W, u, a, b) => { add(W, u, a, -1); add(W, u, b, 1); };
// Zuschlag auf den Abstand bei der Zielwahl (kleiner = lieber). BIAS = so viel kann er höchstens abziehen
export const BIAS = TAK.wund;
export function bias(W, u, d, s, e) { let k = e.hp < W.P[e.p].st[e.t].hp * .5 ? -TAK.wund : 0; if (d.rng && !d.area && e.nd - (u.tgt === e.id && u.o?.k !== 'atk' ? s.atk : 0) > e.hp * 1.3) k += TAK.fern; return k; }
// Alarm: In der Nähe wird Eigenes angegriffen. Dann sehen Untätige weiter und ziehen weiter mit, bis eine Weile Ruhe ist
export function alarm(W, u) { const h = W.P[u.p].hurt; if (u.st < 2 && h && W.t - h.t < 12 && (W.t - (u.ht ?? -99) < 12 || dist(u.x, u.y, h.x, h.y) < TAK.ruf[u.st])) u.al = W.t + TAK.dauer; return u.al > W.t ? TAK.weit[u.st] || 0 : 0; }
// „Stellung halten“: höchstens STEP Meter vortreten, um jemanden zu treffen, dann zurück auf den Platz. Der Speerwall (18) rührt sich nicht: Seine Spieße fangen Reiter nur im Stehen ab. Fußvolk, das drei Sekunden steht (u.fe = seit wann), ist von vorn und von der Seite schwerer zu treffen
export const STEP = 2.6;
// Belagerungsgerät lässt sich bis 1,3 m verschieben, ehe es zurückrollt: Sonst drängeln sich breite Geräte auf engen Plätzen endlos hin und her
export function holdOn(W, u, e, s, d, spd) {
  u.fe ||= W.t; if (e) { const ex = e.k === 'b' ? e.cx : e.x, ey = e.k === 'b' ? e.cy : e.y, near = u.fm !== 18 && !(u.ln && d.rng) && e.k === 'u' && !u.on && !W.ship(u) && !UNITS[u.t].tags.includes('siege') && dist(ex, ey, u.hx, u.hy) < Math.max(s.rng || 0, d.r + .8) + STEP && dist(u.x, u.y, u.hx, u.hy) < STEP; if (W._fight(u, e, s, near)) return; }
  const sg = UNITS[u.t].tags.includes('siege'), D = dist(u.x, u.y, u.hx, u.hy), far = sg && !u.hn ? 1.3 : .5;      // u.hn: gezogene Aufstellung (js/aufstellen.js), auch Geräte rücken genau auf ihren Platz
  if (sg && !e && D > far) { u.hw ||= W.t; if (W.t - u.hw > 80 && D < 8) { u.hx = u.x; u.hy = u.y; u.hw = 0; u.mv = null; return; } } else if (u.hw) u.hw = 0;      // acht Sekunden vergeblich gerollt: Der Platz ist verstellt, dann bleibt es hier stehen
  if (D > far) W.go(u, u.hx, u.hy, .3, null, spd); else if (u.mv) u.mv = null;
}
// Aufgestellte Reihe (u.ln, sechs und mehr, nicht bei Locker und Schützenkette): Nach einem Laufbefehl (nicht nach dem Angriffsmarsch) läuft niemand von selbst los, sonst stehen die Schützen dahinter allein. 2 = Schützen dabei, bleibt immer. 1 = nur Nahkämpfer: Wer drei Sekunden beschossen wird, ohne jemanden zu erreichen, greift nach Haltung an. true = steht
export function row(W, u, e) { if (u.ln === 2 || u.st || e || W.t - (u.ht ?? -99) > 30) { u.lw = 0; return true; } u.lw = u.lw || W.t; if (W.t - u.lw > 30) { u.ln = 0; return false; } return true; }
// Gedränge, nur ohne Befehl (wer angreift, drängt weiter, sonst verlieren Schwerter gegen Musketen): Kommt ein Nahkämpfer eine halbe Sekunde lang nicht näher an sein Ziel, weil Kameraden vor ihm stehen, bleibt er stehen und wartet, statt sich hin und her schieben zu lassen (u.wz = bis wann, u.wq = bester Abstand, u.wt = seit wann, u.we = Ziel)
export function waits(W, u, e, q) {
  if (u.we !== e.id) { u.we = e.id; u.wq = q; u.wt = W.t; u.wz = 0; } const X = e.x - u.x, Y = e.y - u.y, l = Math.sqrt(X * X + Y * Y) || 1;
  if (u.wz > W.t) { if (Math.abs(q - u.wq) > .7) { u.wz = 0; u.wq = q; u.wt = W.t; return false; } u.mv = null; u.act = 0; u.vx = X / l; u.vy = Y / l; u.fx = u.vx; u.fy = u.vy; return true; }
  if (q < u.wq - .1) { u.wq = q; u.wt = W.t; return false; } if (W.t - u.wt < 5) return false; let n = 0; W.near(u.x + X / l * .5, u.y + Y / l * .5, .55, v => { if (v !== u && v.p === u.p && v.mvd !== W.t) n = 1; }); u.wt = W.t; u.wq = q; if (!n) return false; u.wz = W.t + 12 + u.id % 7; return true;
}
// c = Richtung des Angriffs (1 von vorn, −1 von hinten)
export const braced = (W, e) => e.st === 2 && !e.o && e.fe > 0 && W.t - e.fe > TAK.ruhe && !e.on && e.t !== 'worker' && UNITS[e.t].tags.includes('inf');
export const brace = (W, e, c, siege) => (!siege && c > -.35 && braced(W, e) ? TAK.fest : 1);
