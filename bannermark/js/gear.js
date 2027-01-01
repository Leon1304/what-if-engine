// Sichtbare Verbesserungen: legt Ausrüstung aus assets/gear.glb über die Figuren. Schmiede → Panzer (plate), Halsschutz und Schurz (mail), Klingen (melee, Farbe im Schattierer); Truppenstufe → Umhang und Fahnen (rang), Decke für Reittiere (ross).
import { STIL_W1 } from './voelker_w1.js'; import { STIL_W2 } from './voelker_w2.js';
import * as THREE from 'three';
import { LIB } from './assets.js'; import { UNITS, lift } from './data.js'; import { BIT, BLADE } from './figs.js'; import { hash } from './num.js';
// Stil je Volk: a Stahl, b Bronze, l Lamellen und Lack, h Fell, Baumwolle und Perlen
const STIL = ['a', 'b', 'a', 'a', 'h', 'h', 'h', 'a', 'b', 'b', 'l', 'b', 'a', 'h', 'a', 'l', 'h', 'h', 'b', 'a', 'a', 'l', 'a', 'b', 'l', 'a', 'l', 'a',
  'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b', 'b', ...STIL_W1, ...STIL_W2], LEGS = BIT.leg0 | BIT.leg1 | 64, TOP = 5, NONE = [], M = new THREE.Matrix4(), T = new THREE.Matrix4();
export const step = (p, k) => { for (let i = TOP; i; i--) if (p.tech?.[k + i]) return i; return 0; };
const pick = (a, n) => { for (; n > 0; n--) if (LIB[a + n]) return a + n; return null; };
// Figuren ohne Menschengestalt (Bäume, Irrlicht, Karren, Jungdrache, Koloss): Helme und Schurze passen ihnen nicht
const NUR = /^(f46|f52|sp45b|sp46b|sp49b|sp50b)$/;      // sie tragen nur den Umhang ihrer Stufe, Riesen in Schulterhöhe (seat)
// Ausrüstung einer Truppe: Modellnamen, dazu L.blade = Stufe der Waffe. Siedler, Kundschafter, Wild und Geschütze tragen keine
export function gear(p, t) {
  const u = UNITS[t], g = u.tags; if (!p || p.f == null || t === 'worker' || t === 'scout' || !LIB.k_ross_1) return NONE; const r = Math.min(TOP, Math.round(lift(t, p.up?.[t]))), L = [];
  if (t === 'mammut') return L; if (g[0] === 'ship') { const n = t === 'war' && pick('k_war_', r); if (n) L.push(n); return L; } if (g.includes('ele')) { const n = pick(t === 'f37' && LIB.k_eleh_1 ? 'k_eleh_' : 'k_ele_', Math.max(r, step(p, 'plate')));      // k_eleh: ohne Fahnen, dort sitzt die Haudah
     if (n) L.push(n); return L; } if (!g.includes('inf') && !g.includes('cav')) return NONE;
  const s = STIL[p.f] || 'a', add = n => n && L.push(n); if (NUR.test(t)) { add(pick('k_rang_a_', r)); return L; } add(pick(`k_mail_${s}_`, step(p, 'mail'))); add(pick(`k_plate_${s}_`, step(p, 'plate'))); add(pick(`k_rang_${s === 'h' ? 'h' : 'a'}_`, r)); if (g.includes('cav')) add(pick('k_ross_', r)); const w = u.atk && !u.heal ? step(p, u.rng ? 'shot' : 'melee') : 0; L.blade = w && u.rng ? w + 8 : w; return L;
}
// Rückenfahne: nur vereinzelt trägt ein Soldat eine, etwa jeder zwölfte. Samurai und Jadeläufer haben ihre eigene, alle anderen ab Truppenstufe 3 → Liste mit Fahne oder dieselbe Liste
export const FAHNE = .08; const mitF = new WeakMap();
export function flagged(L, p, t, id) {
  if (!p || hash(id, 47) >= FAHNE || NUR.test(t)) return L; const g = UNITS[t].tags, foot = g.includes('inf') || g.includes('cav'); if (!foot || g.includes('ele') || g.includes('support') || g.includes('siege') || t === 'worker' || t === 'scout') return L;
  let m = mitF.get(L); if (!m) mitF.set(L, m = new Map()); const own = p.f === 10 ? 'k_rf_10' : t === 'f6' ? 'k_rf_6' : null, r = L.find(n => n.startsWith('k_rang_')), f = own || r && r.replace('k_rang_', 'k_rf_'); if (!f || !LIB[f]) return L;
  let o = m.get(f); if (!o) { o = [...L, f]; o.blade = L.blade; m.set(f, o); } return o;
}
export const blade = L => BLADE * (L && L.blade || 0);
// Reiter sitzen höher: Abstand der Schultern zum Fußvolk
const SIT = new Map(); export function seat(n) { let o = SIT.get(n); if (!o) { const a = LIB[n]?.parts.find(q => q.name === 'armR')?.p || [0, .385, 0], cav = /^u_f(46|52)/.test(n) || !!LIB[n]?.parts.some(q => q.name === 'leg3'); const [s, h] = mass(n, cav); SIT.set(n, o = cav ? [a[1] - .385 * h, a[2], s, h] : [0, 0, s, h]); } return o; }
// Die neu modellierten Truppen (stil.js) sind größer als die alten: Ausrüstung wächst im selben Maß mit
export const mass = (n, cav) => (LIB[n]?.neu ? [1.19, cav ? 1.27 : 1.41] : [1, 1]);      // [Breite, Höhe]
// Welche Truppen eine Forschung sichtbar verändert (zum Aufleuchten)
export function touches(tech, k, t) { if (tech?.unit) return tech.unit === t; const u = UNITS[t], g = u.tags; if (!g.includes('inf') && !g.includes('cav') || t === 'worker' || t === 'scout') return false; return /^(plate|mail)\d/.test(k) || (u.rng ? /^shot\d/ : /^melee\d/).test(k); }
// Ein Stück anlegen: put(Modell, Lage, ausgeblendete Teile). hide wie bei der Figur; der Schnitt am Hals lässt Umhang und Fahnen stehen
export function dress(L, n, B, hide, put) {
  if (!L || !L.length) return; hide %= BLADE; const [dy, dz, gs, gh] = seat(n); for (const m of L) {
    if (/^k_(ele|war)/.test(m)) { put(m, B, 0); continue; } const ross = m[2] === 'r' && m[3] === 'o'; M.copy(B); if (dy) M.multiply(T.makeTranslation(0, dy, dz)); if (gs !== 1) { if (ross) M.copy(B); else M.multiply(T.makeScale(gs, gh, gs)); } let h = hide; if (ross) h = 0; else { if (h > 255) { const wide = Math.floor(h / 1024) % 2; h = m[2] === 'r' && !wide ? h & 255 : h % 2048 + 2048 * Math.round((Math.floor(h / 2048) / 100 - dy) / gh * 100); } if (dy) h |= LEGS; } put(m, M, h);
  }
}
