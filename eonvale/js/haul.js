// Warenfluss: Jede Ware liegt erst vor dem Haus, in dem sie entsteht, und zählt erst, wenn sie jemand ins Lager getragen hat. Werkstätten, Baustellen,
// Bauwerk und Vorposten bekommen ihr Material genauso gebracht. Wer keine Aufgabe hat, ist Träger. Läuft beim Host; scene.js/folk.js zeigen S.trip nur an.
// Gebäude: o = fertige Waren vor dem Haus, i = { ware: menge } angeliefert, e = 1 wird verpflegt, u = Auslastung 0–1, c = Baustelle { q: Waren je Fuhre, k: geliefert, w: gebaut, W: Arbeit, up }
// Fuhre (S.trip): { f: Träger (Bewohner-Nr., Spieler-Id oder -1… = Esel), r: Ware, n: Menge, a: von, b: nach, p: 0 hingehen / 1 tragen, t, d: Zeit, s: 1 = Material für eine Baustelle }
import { C, dist, way, nearStore } from './grid.js';
import { RES, NODE_RES, SITE, gross, mult, lvl, site, slots, YIELD, free, finish } from './sim.js';
export const SPEED = 2.6, HANDLE = .7, CART = 3, DONKEY = 5, OUT = 6, STOCK = 3, SECS = 80;      // SECS: eine Last = so viele Sekunden Arbeit einer Person
export const PRIOS = ['mix', 'site', 'goods'];
// Was eine Werkstatt je Stück Ergebnis verbraucht
export const input = (S, j) => ({ mill: { food: 1 }, bakery: { flour: 1 }, smith: { ore: 1, wood: 1 }, saw: { wood: 1 }, arms: [{ wood: 7, stone: 5 }, { wood: 30, stone: 24 }, { ore: 22, wood: 40 }][S.age] }[j] || null);
export const WORKS = ['food', 'wood', 'stone', 'mine', 'mill', 'bakery', 'smith', 'saw', 'arms'];
export const FEED = 1.6, feedRes = S => (S.age === 2 ? 'bread' : 'food'), eat = (S, b) => (S.eff[SITE[b.t].job] || 0) * .2 * unit(S, feedRes(S) === 'bread' ? 'bakery' : 'food');
// Leistung einer Person ohne Fest, Wetter und Feuer (Grundlage für Lasten und Stapel)
function unit(S, j) { const q = { ...S, fest: 0, foray: 0, buff: {}, fire: 100 }; return YIELD[j][S.age] * mult(q, j); }
export const load = (S, j) => (j === 'arms' ? 1 : Math.max(1, Math.round(unit(S, j) * SECS))), cap = (S, j) => load(S, j) * (j === 'arms' ? 3 : OUT);
const makes = r => WORKS.find(j => NODE_RES[j] === r);
// Wie knapp ist eine Ware? 1 = leer, 0 = reichlich da. Träger und Automatik kümmern sich zuerst um Knappes.
export const scarce = (S, r) => { const j = makes(r); return j ? 1 / (1 + S.res[r] / (load(S, j) * (j === 'arms' ? 3 : 14))) : .5; };
export const armsCap = S => 2 + slots(S, 'guard');
export const fed = (S, b) => !!b?.e && (b.i?.[feedRes(S)] || 0) > 0;

// ---------- Baustellen ----------
export const plan = (cost, n) => { const L = Object.entries(cost || {}).filter(([r]) => r !== 'know'), t = L.reduce((a, [, v]) => a + v, 0), q = []; if (!t) return q; n = Math.max(n, L.length); const left = L.map(([r, v]) => [RES.indexOf(r), Math.max(1, v / t * n)]); while (q.length < n) { left.sort((a, b) => b[1] - a[1]); q.push(left[0][0]); left[0][1]--; } return q.sort((a, b) => b - a); };
// Alles, woran gerade gebaut wird: [Ort, Baustelle]
export function sites(S) { const o = S.b.filter(b => b.c).map(b => [b.id, b.c]); if (S.claim) o.push([-2, S.claim.c]); if (S.mon.c && S.mon.paid && !S.mon.done) o.push([-1, S.mon.c]); return o; }
export const ready = c => c.W * (c.q.length ? Math.min(1, (c.k + .25) / c.q.length) : 1);     // so weit darf gebaut werden, bis mehr Material da ist
// Bauleute verteilen sich auf alle Baustellen mit Material, Träger packen nebenbei mit an. extra = { ort: Arbeit der Spieler }
export function build(S, dt, power, extra, rnd) {
  const L = sites(S), open = L.filter(([, c]) => c.w < ready(c)), small = open.filter(([i]) => i !== -1).length, big = open.length - small;
  for (const [id, c] of L) { const p = id === -1 ? power * (small ? .3 : 1) + .15 : power * (big ? .7 : 1) / Math.max(1, small) + [.3, .7, 1.4][S.age] + (id === -2 ? (S.eff.scout || 0) * [.3, .7, 1.6][S.age] : 0); c.w = Math.min(c.W, Math.max(c.w, Math.min(ready(c), c.w + (c.w < ready(c) ? p * dt : 0) + (extra[id] || 0)))); if (c.k >= c.q.length && c.w >= c.W - 1e-6) finish(S, id, rnd); }
}

// ---------- Träger ----------
export const donkeys = S => (S.age ? S.b.reduce((a, b) => a + (b.t === 'store' && !b.d && !(b.c && !b.c.up) ? b.l - 1 : 0), 0) : 0);
// Alle, die gerade tragen können: [Kennung, Ort, Faktor für die Last, Tempo]
function crew(S) {
  const o = []; for (const f of S.folk) if (!f.j && !f.w) o.push([f.i, f.at || 0, 1, 1]); const n = donkeys(S); S.dk ||= []; S.dk.length = n; for (let k = 0; k < n; k++) o.push([-1 - k, S.dk[k] ||= 0, DONKEY, 1]);
  for (const [id, p] of Object.entries(S.players)) if (p.on && p.work === 'haul') o.push([id, p.at || 0, 2, 1.7]); return o;
}
const move = (S, f, at) => { if (typeof f === 'string') { if (S.players[f]) S.players[f].at = at; } else if (f < 0) S.dk[-1 - f] = at; else { const x = S.folk.find(x => x.i === f); if (x) { if (at) x.at = at; else delete x.at; } } };
const bld = (S, id) => S.b.find(b => b.id === id), isStore = (S, id) => !id || bld(S, id)?.t === 'store';
export function drop(S, t) { if (t.p && !t.s) S.res[RES[t.r]] += t.n; }                    // Träger fällt aus: Ware kommt ins Lager, nichts geht verloren
export const lag = (S, a, b, sp = 1) => dist(S, a, b) * C / SPEED / sp;
export const carriers = S => free(S) + donkeys(S), idle = S => Math.max(0, free(S) - S.trip.filter(t => typeof t.f === 'number' && t.f >= 0).length);

export function haul(S, dt, acc) {
  const L = crew(S), ok = new Map(L.map(c => [c[0], c])), here = id => id < 1 || !!bld(S, id), target = t => (t.s ? sites(S).some(([i]) => i === t.b) : here(t.b));
  S.trip = S.trip.filter(t => { if (ok.has(t.f) && here(t.a) && target(t)) return true; drop(S, t); return false; });
  for (const t of S.trip) {
    t.t += dt; const w = ok.get(t.f); while (t.t >= t.d && !t.x) {
      t.t -= t.d; const R = RES[t.r], A = bld(S, t.a), B = bld(S, t.b);
      if (!t.p) { if (!t.s) { if (isStore(S, t.a)) { t.n = Math.min(t.n, S.res[R]); S.res[R] -= t.n; acc[R] = (acc[R] || 0) - t.n; } else { t.n = Math.min(t.n, A.o || 0); A.o -= t.n; } if (t.n < .05) { t.x = 1; move(S, t.f, t.a); break; } } t.p = 1; t.d = lag(S, t.a, t.b, w[3]) + HANDLE; }
      else { t.x = 1; move(S, t.f, t.b); if (t.s) { const c = sites(S).find(([i]) => i === t.b)?.[1]; if (c) c.k = Math.min(c.q.length, c.k + t.n); } else if (isStore(S, t.b)) { S.res[R] += t.n; acc[R] = (acc[R] || 0) + t.n; } else { B.i ||= {}; B.i[R] = (B.i[R] || 0) + t.n; } }
    }
  }
  S.trip = S.trip.filter(t => !t.x); const busy = new Set(S.trip.map(t => t.f)), rest = L.filter(c => !busy.has(c[0])), T = tasks(S);
  for (const q of T.sort((a, b) => b.w - a.w)) {
    let n = 0; while (rest.length && q.max >= q.L * (n ? .9 : q.min) && n++ < 12) {
      let k = 0, bd = 1e9; rest.forEach((c, i) => { const d = lag(S, c[1], q.a, c[3]); if (d < bd) { bd = d; k = i; } }); const [c] = rest.splice(k, 1), m = c[2] * (c[2] < 3 && q.car && way(S, q.a, q.b).s >= .7 ? CART : 1), v = Math.min(q.max, q.L * m);
      S.trip.push({ f: c[0], r: q.r, n: v, a: q.a, b: q.b, p: 0, t: 0, d: bd + .05, ...(q.s ? { s: 1 } : {}), ...(m >= CART && c[2] < 3 ? { c: 1 } : {}) }); q.max -= v; if (q.q) q.r = q.q[Math.min(q.q.length - 1, q.g += v)];
    } if (!rest.length) break;
  }
  const open = T.filter(q => q.max >= q.L * .9).length; S.lag += (open - S.lag) * Math.min(1, dt / 12);
}
// Was liegt an? w = Dringlichkeit, L = eine Last, max = Menge, min = kleinste lohnende Fuhre (Anteil einer Last)
function tasks(S) {
  const T = [], out = {}, inn = {}, add = (o, k, v) => (o[k] = (o[k] || 0) + v); for (const t of S.trip) { if (t.s) add(inn, 's' + t.b, t.n); else { if (!t.p) add(out, isStore(S, t.a) ? 'r' + t.r : t.a, t.n); add(inn, t.b + '.' + t.r, t.n); } }
  sites(S).forEach(([id, c], k) => { const g = inn['s' + id] || 0, m = c.q.length - c.k - g; if (m > 0) T.push({ w: 3.2 - k * .08 + (S.prio === 'site' ? 4 : 0) - (id === -1 ? .6 : 0), s: 1, a: nearStore(S, id), b: id, r: c.q[Math.min(c.q.length - 1, c.k + g)], q: c.q, g: c.k + g, L: 1, min: 1, max: m, car: 1 }); });
  const bring = (b, R, want, L, w) => {                      // Ware R zu Gebäude b: aus dem Lager oder direkt vom Erzeuger, wenn der näher ist
    const r = RES.indexOf(R), miss = want - (b.i?.[R] || 0) - (inn[b.id + '.' + r] || 0); if (miss < L * .6) return; const st = nearStore(S, b.id), s = site(S, makes(R)), far = s && !s.d && s.id !== b.id ? dist(S, s.id, b.id) : 1e9, pile = s ? (s.o || 0) - (out[s.id] || 0) : 0, stock = S.res[R] - (out['r' + r] || 0);
    if (pile >= L * .5 && (far < dist(S, st, b.id) || stock < L * .5)) { T.push({ w, a: s.id, b: b.id, r, L, min: .5, max: Math.min(miss, pile), car: 1 }); add(out, s.id, Math.min(miss, pile, L)); } else if (stock >= Math.min(L, miss) * .5) T.push({ w, a: st, b: b.id, r, L, min: .3, max: Math.min(miss, stock), car: 1 });
  };
  const gp = S.prio === 'goods' ? 2.5 : 0;
  for (const j of WORKS) {
    const b = site(S, j); if (!b || !lvl(S, j)) continue; const I = input(S, j), L = load(S, j);
    if (I && S.jobs[j] && !(j === 'arms' && S.res.arms + (b.o || 0) >= armsCap(S)) && !(j === 'saw' && S.res.wood < S.res.plank * .5)) for (const R in I) { const l = L * I[R] * (j === 'arms' ? .5 : 1); bring(b, R, l * STOCK, l, 1.6 + gp + 2.2 * scarce(S, NODE_RES[j]) + ((b.i?.[R] || 0) < l * .5 ? 1 : 0)); }
    const n = (b.o || 0) - (out[b.id] || 0); if (n >= L * .3) T.push({ w: .6 + gp + 3 * scarce(S, NODE_RES[j]) + .8 * Math.min(1, n / cap(S, j)) - (n < L * .95 ? 1.2 : 0), a: b.id, b: nearStore(S, b.id), r: RES.indexOf(NODE_RES[j]), L, min: n < L * .95 ? .3 : .95, max: n, car: 1 });
  }
  for (const b of S.b) if (b.e && !b.d && SITE[b.t].job && S.jobs[SITE[b.t].job] && lvl(S, b.t)) { const R = feedRes(S), l = load(S, R === 'bread' ? 'bakery' : 'food'); bring(b, R, l * 1.6, l, 2.2); }
  return T;
}

// ---------- Herstellen ----------
export function produce(S, dt, acc) {
  for (const j of WORKS) {
    const b = site(S, j), I = input(S, j), g = gross(S, j); if (!b || !lvl(S, j)) { if (!I && g > 0) { S.res[NODE_RES[j]] += g * dt; acc[NODE_RES[j]] = (acc[NODE_RES[j]] || 0) + g * dt; } continue; }      // ohne Haus sammeln sie selbst und bringen es mit
    let k = g > 0 ? 1 : 0, v = g * dt; if (I) for (const r in I) k = Math.min(k, v > 0 ? (b.i?.[r] || 0) / (v * I[r]) : 0); const room = cap(S, j) - (b.o || 0); if (v > 0) k = Math.max(0, Math.min(k, room / v)); v *= k; b.o = (b.o || 0) + v; if (I && v > 0) for (const r in I) b.i[r] = Math.max(0, b.i[r] - v * I[r]);
    if (g > 0) b.u = (b.u ?? 1) + (k - (b.u ?? 1)) * Math.min(1, dt / 8); else delete b.u;
  }
  for (const b of S.b) if (b.e && fed(S, b)) { const R = feedRes(S); b.i[R] = Math.max(0, b.i[R] - eat(S, b) * dt); }
}
// Warum steht die Werkstatt? 'in' = Ware fehlt (samt Namen), 'out' = niemand holt ab, '' = läuft
export function stall(S, j) { const b = site(S, j); if (!b || !(S.jobs[j] > 0) || (b.u ?? 1) > .93) return ''; if ((b.o || 0) > cap(S, j) * .85) return 'out'; const I = input(S, j); if (!I) return ''; return Object.keys(I).sort((x, y) => (b.i?.[x] || 0) / I[x] - (b.i?.[y] || 0) / I[y])[0]; }
// Wie viele Träger die Automatik freihält
export const wanted = S => Math.max(1, Math.round(S.pop * .15) + Math.min(Math.ceil(S.pop * .15), Math.round(S.lag * .8)) + (sites(S).length ? 1 : 0) - Math.min(3, donkeys(S)));
