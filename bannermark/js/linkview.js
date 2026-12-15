// Stege, Bögen, Gänge und Leinen zwischen nahen Wohnhäusern zeichnen (Paare aus links.js). Nur Optik, die Simulation bleibt unberührt;
// Figuren gehen darunter durch. Neu geplant wird nur, wenn sich an den Häusern etwas ändert (Bau, Ausbau, Abriss, Brand, Bündnis), sonst
// setzt jedes Bild die fertigen Matrizen als Exemplare (instanziert wie die Mauern). Modelle je Baustil: s<i>_steg, s<i>_leine, s<i>_mast.
import * as THREE from 'three';
import { C, STYLE } from './data.js'; import { LIB } from './assets.js'; import { deck } from './pose.js'; import { pairs } from './links.js';
// seg: Länge eines Stegstücks · one: ein Stück, als Ganzes gestreckt · sag: Durchhang · post: Säulen an beiden Enden · none: kein Steg, nur Leinen
const LOOK = [{ seg: .75 }, { one: 1 }, { none: 1 }, { seg: .5, sag: .1 }, { seg: .9, post: 1, up: .25 }, { seg: .8 }];
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), P = new THREE.Vector3(), S = new THREE.Vector3(), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const yaw = b => (b.r || 0) * Math.PI / 2, stage = (W, h) => { const m = /fhome_\d+_(\d)/.exec(h.s.n); return m ? +m[1] : Math.min(2, h.b.lv ?? W.P[h.b.p]?.age ?? 0); };      // Ausbaustufe am gezeigten Modell
// Höhe eines Hausmodells entlang einer Linie vom Mittelpunkt nach außen (Welt-Richtung d, quer versetzt um o), Ergebnis je 0,05 bis 1,45
const PRO = new Map();
function profile(n, a, dx, dz, o) {
  const k = n + '|' + Math.round(a * 100) + '|' + dx + dz + '|' + o.toFixed(2); let L = PRO.get(k); if (L) return L; L = []; const c = Math.cos(a), s = Math.sin(a), px = dz ? 1 : 0, pz = dx ? 1 : 0;
  for (let i = 0; i <= 29; i++) { const t = i * .05, x = dx * t + px * o, z = dz * t + pz * o; L.push(deck(n, x * c - z * s, x * s + z * c)); }
  PRO.set(k, L); return L;
}
// vorderste Stelle (von außen gesucht), an der das Haus mindestens y hoch ist; -1 = nirgends
const wall = (L, y) => { for (let i = L.length - 1; i >= 2; i--) if (L[i] >= y) return i * .05; return -1; };
export class Links {
  constructor(v) { this.v = v; this.L = []; this.sig = -1; this.t = -1; }
  reset() { this.sig = -1; this.t = -1; }
  // je Bild: bei neuem Takt prüfen, ob sich etwas geändert hat; dann alle sichtbaren Teile setzen
  update(on) {
    const v = this.v, W = v.W; if (!W) return; if (W.t !== this.t) { this.t = W.t; const s = this._sig(); if (s !== this.sig) { this.sig = s; this._plan(); } }
    for (const q of this.L) if (on(q.x, q.z)) for (const [n, m] of q.I) v.put(n, m, q.col, 0, 0, q.seed);
  }
  // Zählt ein Haus mit? Fremde Häuser im Nebel behalten den Stand, in dem man sie zuletzt gesehen hat (s.lk), sonst verriete ein Steg, was dort geschieht
  _ok(b, s) { const W = this.v.W; if (!s || s.gone || b.p < 0) return 0; if (this.v.seesB(b)) s.lk = b.done && !b.dead && b.hp >= W.maxHp(b) * .3 && LIB[s.n] ? 1 : 0; return s.lk | 0; }
  // Fingerabdruck aller Häuser, die zählen könnten, und der Bündnisse
  _sig() {
    const W = this.v.W, bs = this.v.bs; let h = W.P.length; for (const p of W.P) h = Math.imul(h ^ (p.team + 7), 16777619) >>> 0;
    for (const b of W.B) { if (b.t !== 'house') continue; const s = bs.get(b.id), n = s?.n || ''; let k = b.id * 131 + b.x * 7 + b.y * 13 + (b.p + 3) * 17 + this._ok(b, s) * 19 + (b.v | 0) * 11 + (b.r | 0) * 29; for (let i = 0; i < n.length; i++) k = Math.imul(k ^ n.charCodeAt(i), 16777619); h = Math.imul(h ^ k, 2654435761) >>> 0; }
    return h;
  }
  _plan() {
    const v = this.v, W = v.W, N = W.N, H = []; this.L = [];
    for (const b of W.B) { if (b.t !== 'house') continue; const s = v.bs.get(b.id); if (!s?.lk) continue; H.push({ id: b.id, x: b.x, y: b.y, w: b.w, h: b.h, p: b.p, b, s }); }
    const by = new Map(H.map(h => [h.id, h])), busy = (i, j) => { if (i < 0 || j < 0 || i >= N || j >= N) return true; const c = j * N + i; return W.occ[c] !== 0 || (W.res[c] > 0 && W.res[c] < 5); };
    for (const q of pairs(H, (p, r) => p === r || W.ally(p, r), busy)) { const o = this._link(by.get(q.a), by.get(q.b), q); if (o) this.L.push(o); }
  }
  // Teile einer Verbindung: A links bzw. oben, B rechts bzw. unten
  _link(A, B, q) {
    const v = this.v, W = v.W, st = STYLE[W.P[A.p]?.f] ?? 0, lk = LOOK[st] || LOOK[0], dx = q.ax ? 0 : 1, dz = q.ax ? 1 : 0, ax = A.b.cx, az = A.b.cy, bx = B.b.cx, bz = B.b.cy, mp = q.m * C;
    // Linie quer verschieben, bis beide Häuser dort eine Wand in Steghöhe haben (Höfe, Gärten und Vorbauten liegen oft genau in der Mitte)
    const D = [0, -.45, .45, -.9, .9].filter(d => Math.abs(d) <= (q.w || 1) * C / 2 - .35), deep = lk.post ? .3 : 0, tall = Math.min(stage(W, A), stage(W, B)) >= 1 && !lk.none;
    const fit = d => { const oA = mp + d - (q.ax ? ax : az), oB = mp + d - (q.ax ? bx : bz), LA = profile(A.s.n, yaw(A.b), dx, dz, oA), LB = profile(B.s.n, yaw(B.b), -dx, -dz, oB), lo = Math.min(Math.max(...LA), Math.max(...LB)), o = { oA, oB, LA, LB, lo };
      if (tall && lo > 1.6) { const y = clamp(lo * .46, .85, 1.45) + (lk.up || 0), tA = wall(LA, y + .3), tB = wall(LB, y + .3); if (tA >= deep && tB >= deep) return { ...o, kind: 'steg', y, tA, tB }; }
      const y = clamp(lo * .5, .8, 1.25); return { ...o, kind: 'leine', y, tA: wall(LA, y + .06), tB: wall(LB, y + .06) }; };
    const F = D.map(fit), f = F.find(o => o.kind === 'steg') || F.find(o => o.tA >= 0 && o.tB >= 0) || F[0], { oA, oB, kind, y } = f, I = []; let { tA, tB } = f;
    const pa = (t, o) => [q.ax ? ax + o : ax + t, q.ax ? az + t : az + o], pb = (t, o) => [q.ax ? bx + o : bx - t, q.ax ? bz - t : bz + o];
    const yA = A.s.y, yB = B.s.y, mastA = tA < 0, mastB = tB < 0; if (mastA) tA = 1.2; if (mastB) tB = 1.2;
    const [x0, z0] = pa(Math.max(.2, tA - (kind === 'steg' ? .12 : 0)), oA), [x1, z1] = pb(Math.max(.2, tB - (kind === 'steg' ? .12 : 0)), oB), Y0 = yA + y, Y1 = yB + y, L = Math.hypot(x1 - x0, z1 - z0);
    if (L < .3 || L > 7.5) return null; const ry = q.ax ? -Math.PI / 2 : 0, s = st;
    // Stück von (X0, Y0, Z0) nach (X1, Y1, Z1), Modell entlang +x
    const piece = (n, X0, H0, Z0, X1, H1, Z1, sy = 1) => { const d = Math.hypot(X1 - X0, Z1 - Z0); E.set(0, ry, Math.atan2(H1 - H0, d), 'YXZ'); M.compose(P.set(X0, H0, Z0), Q.setFromEuler(E), S.set(Math.hypot(d, H1 - H0), sy, 1)); I.push([n, M.clone()]); };
    const mast = (n, X, H0, Z, h) => { M.compose(P.set(X, H0, Z), Q.setFromEuler(E.set(0, ry, 0)), S.set(1, h, 1)); I.push([n, M.clone()]); };
    if (kind === 'steg') {
      const n = `s${s}_steg`; if (!LIB[n]) return null;
      if (lk.one) piece(n, x0, Y0, z0, x1, Y1, z1);
      else { const k = Math.max(1, Math.round(L / lk.seg)), at = i => { const u = i / k, sag = lk.sag ? lk.sag * L * 4 * u * (1 - u) : 0; return [x0 + (x1 - x0) * u, Y0 + (Y1 - Y0) * u - sag, z0 + (z1 - z0) * u]; }; for (let i = 0; i < k; i++) { const a = at(i), b = at(i + 1); piece(n, a[0], a[1], a[2], b[0], b[1], b[2]); } }
      if (lk.post && LIB[`s${s}_mast`]) { const [ex0, ez0] = pa(tA + .12, oA), [ex1, ez1] = pb(tB + .12, oB); mast(`s${s}_mast`, ex0, yA, ez0, y - .08); mast(`s${s}_mast`, ex1, yB, ez1, y - .08); }
    } else {
      const n = `s${s}_leine`; if (!LIB[n]) return null; const k = Math.max(2, Math.round(L / .55)), sag = Math.min(.35, .05 + L * .05), at = i => { const u = i / k; return [x0 + (x1 - x0) * u, Y0 + (Y1 - Y0) * u - sag * 4 * u * (1 - u), z0 + (z1 - z0) * u]; };
      for (let i = 0; i < k; i++) { const a = at(i), b = at(i + 1); piece(n, a[0], a[1], a[2], b[0], b[1], b[2]); }
      if (LIB[`s${s}_mast`]) { if (mastA) mast(`s${s}_mast`, x0, yA, z0, y + .02); if (mastB) mast(`s${s}_mast`, x1, yB, z1, y + .02); }
    }
    return { a: A.id, b: B.id, kind, x: (x0 + x1) / 2, z: (z0 + z1) / 2, col: v.col(A.p), seed: (A.id * 7 + B.id) % 97, I };
  }
}
