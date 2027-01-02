// Sichtbare Verbesserungen: legt Ausrüstung aus assets/gear.glb über die Figuren. Schmiede → Panzer (plate), Halsschutz und Schurz (mail), Klingen (melee, Farbe im Schattierer); Truppenstufe → Umhang und Fahnen (rang), Decke für Reittiere (ross).
import { STIL_W1 } from './voelker_w1.js'; import { STIL_W2 } from './voelker_w2.js';
import * as THREE from 'three';
import { LIB } from './assets.js'; import { UNITS, lift } from './data.js'; import { BIT, BLADE } from './figs.js'; import { hash } from './num.js';
// Im neuen Bildstil kommen die Teile aus assets/sk.glb (blender/stil_ausruestung.py): klein, je Kulturgruppe (GRUPPE) eigen und je Figur angepasst (sitz). Fehlt die Datei oder gilt ?stil=0, tragen alle die alten aus gear.glb
// Stil je Volk: a Stahl, b Bronze, l Lamellen und Lack, h Fell, Baumwolle und Perlen
const STIL = ['a', 'b', 'a', 'a', 'h', 'h', 'h', 'a', 'b', 'b', 'l', 'b', 'a', 'h', 'a', 'l', 'h', 'h', 'b', 'a', 'a', 'l', 'a', 'b', 'l', 'a', 'l', 'a',
  'a', 'a', 'a', 'a', 'a', 'a', 'a', 'b', 'b', ...STIL_W1, ...STIL_W2], LEGS = BIT.leg0 | BIT.leg1 | 64, TOP = 5, NONE = [], M = new THREE.Matrix4(), T = new THREE.Matrix4();
// Kulturgruppe je Volk im neuen Stil: a Europa, b Antike, l Ostasien, o Orient, n Norden und Steppe, h Perlen und Baumwolle, p Südsee, w Wald, u Uniform, s Schatten und Ärzte
const GRUPPE = 'aonahhhabb' + 'lbohnlhhbo' + 'ulablabaua' + 'auaanboobn' + 'anuolswsbl' + 'auuabonbnp' + 'aunbobl' + 'p', NAT = /[hpw]/;
export const step = (p, k) => { for (let i = TOP; i; i--) if (p.tech?.[k + i]) return i; return 0; };
const pick = (a, n) => { for (; n > 0; n--) if (LIB[a + n]) return a + n; return null; };
// Figuren ohne Menschengestalt (Bäume, Irrlicht, Karren, Jungdrache, Koloss): Helme und Schurze passen ihnen nicht
const NUR = /^(f46|f52|sp45b|sp46b|sp49b|sp50b)$/;      // sie tragen nur den Umhang ihrer Stufe, Riesen in Schulterhöhe (seat)
// Ausrüstung einer Truppe: Modellnamen, dazu L.blade = Stufe der Waffe. Siedler, Kundschafter, Wild und Geschütze tragen keine
export function gear(p, t) {
  if (LIB.k_ross_a_1?.neu) return neu(p, t);
  const u = UNITS[t], g = u.tags; if (!p || p.f == null || t === 'worker' || t === 'scout' || !LIB.k_ross_1) return NONE; const r = Math.min(TOP, Math.round(lift(t, p.up?.[t]))), L = [];
  if (t === 'mammut') return L; if (g[0] === 'ship') { const n = t === 'war' && pick('k_war_', r); if (n) L.push(n); return L; } if (g.includes('ele')) { const n = pick(t === 'f37' && LIB.k_eleh_1 ? 'k_eleh_' : 'k_ele_', Math.max(r, step(p, 'plate')));      // k_eleh: ohne Fahnen, dort sitzt die Haudah
     if (n) L.push(n); return L; } if (!g.includes('inf') && !g.includes('cav')) return NONE;
  const s = STIL[p.f] || 'a', add = n => n && L.push(n); if (NUR.test(t)) { add(pick('k_rang_a_', r)); return L; } add(pick(`k_mail_${s}_`, step(p, 'mail'))); add(pick(`k_plate_${s}_`, step(p, 'plate'))); add(pick(`k_rang_${s === 'h' ? 'h' : 'a'}_`, r)); if (g.includes('cav')) add(pick('k_ross_', r)); const w = u.atk && !u.heal ? step(p, u.rng ? 'shot' : 'melee') : 0; L.blade = w && u.rng ? w + 8 : w; return L;
}
// Dasselbe mit den neuen Teilen. L.leicht: leichte Schützen tragen weder Hüftplatten noch Beinreifen. Heiler, Träger, Trommler und Sonderwesen (NUR) zeigen nur ihren Rang
function neu(p, t) {
  const u = UNITS[t], g = u.tags; if (!p || p.f == null || t === 'worker' || t === 'scout' || t === 'mammut') return NONE; const r = Math.min(TOP, Math.round(lift(t, p.up?.[t]))), L = [], add = n => n && L.push(n);
  if (g[0] === 'ship') { if (t === 'war') add(pick('k_war_', r)); return L; } if (g.includes('ele')) { add(pick('k_ele_', Math.max(r, step(p, 'plate')))); return L; } if (!g.includes('inf') && !g.includes('cav')) return NONE;
  const s = GRUPPE[p.f] || 'a'; if (!u.heal && !g.includes('support') && !NUR.test(t)) { add(pick(`k_mail_${s}_`, step(p, 'mail'))); add(pick(`k_plate_${s}_`, step(p, 'plate'))); } add(pick(`k_rang_${s}_`, r)); if (g.includes('cav')) add(pick(NAT.test(s) ? 'k_ross_h_' : 'k_ross_a_', r));
  const w = u.atk && !u.heal ? step(p, u.rng ? 'shot' : 'melee') : 0; L.blade = w && u.rng ? w + 8 : w; L.leicht = !!u.rng && g.includes('light'); return L;
}
// Rückenfahne: nur vereinzelt trägt ein Soldat eine, etwa jeder zwölfte. Samurai und Jadeläufer haben ihre eigene, alle anderen ab Truppenstufe 3 → Liste mit Fahne oder dieselbe Liste
export const FAHNE = .08; const mitF = new WeakMap();
export function flagged(L, p, t, id) {
  if (!p || hash(id, 47) >= FAHNE || NUR.test(t)) return L; const g = UNITS[t].tags, foot = g.includes('inf') || g.includes('cav'); if (!foot || g.includes('ele') || g.includes('support') || g.includes('siege') || t === 'worker' || t === 'scout') return L;
  let m = mitF.get(L); if (!m) mitF.set(L, m = new Map()); const own = p.f === 10 ? 'k_rf_10' : t === 'f6' ? 'k_rf_6' : null, r = L.find(n => n.startsWith('k_rang_')), f = own || r && (LIB[r].neu ? r.replace(/k_rang_(.)/, (_, s) => 'k_rf_' + (NAT.test(s) ? 'h' : 'a')) : r.replace('k_rang_', 'k_rf_')); if (!f || !LIB[f]) return L;
  let o = m.get(f); if (!o) { o = [...L, f]; o.blade = L.blade; o.leicht = L.leicht; m.set(f, o); } return o;
}
export const blade = L => BLADE * (L && L.blade || 0);
// Reiter sitzen höher: Abstand der Schultern zum Fußvolk
const SIT = new Map(); export function seat(n) { let o = SIT.get(n); if (!o) { const a = LIB[n]?.parts.find(q => q.name === 'armR')?.p || [0, .385, 0], cav = /^u_f(46|52)/.test(n) || !!LIB[n]?.parts.some(q => q.name === 'leg3'); const [s, h] = mass(n, cav); SIT.set(n, o = cav ? [a[1] - .385 * h, a[2], s, h] : [0, 0, s, h]); } return o; }
// Die neu modellierten Truppen (stil.js) sind größer als die alten: Ausrüstung wächst im selben Maß mit
export const mass = (n, cav) => (LIB[n]?.neu ? [1.19, cav ? 1.27 : 1.41] : [1, 1]);      // [Breite, Höhe]
// Welche Truppen eine Forschung sichtbar verändert (zum Aufleuchten)
export function touches(tech, k, t) { if (tech?.unit) return tech.unit === t; const u = UNITS[t], g = u.tags; if (!g.includes('inf') && !g.includes('cav') || t === 'worker' || t === 'scout') return false; return /^(plate|mail)\d/.test(k) || (u.rng ? /^shot\d/ : /^melee\d/).test(k); }
// ---------- Sitz der neuen Teile: je Figur einmal aus ihrem Netz gemessen (Schultergelenke, Brust, Rücken, Gürtel, Hals, Pferdeleib). Die Teile sind in den Maßen von blender/stil.py gebaut (Schulter y .495, x ±.121) ----------
// → { mail, plate, rang, rf, ross, ele } mit je { m: Lage, h: Gruppen, die nicht sitzen und wegbleiben, y, s: Schulterhöhe und Höhenmaß (Schnitt am Hals) }; fehlt ein Eintrag, trägt die Figur das Teil nicht
const SITZ = new WeakMap(), YA = new THREE.Vector3(0, 1, 0), ALL = 255;
export function sitz(n) {
  const e = LIB[n]; if (!e) return {}; let o = SITZ.get(e); if (o) return o; SITZ.set(e, o = {}); const teil = q => e.parts.find(p => p.name === q), R = teil('armR'), A = teil('armL'), l0 = teil('leg0'), l2 = teil('leg2');
  if (teil('trunk') && l0) { o.ele = { m: new THREE.Matrix4().makeTranslation(0, l0.p[1] - .78, 0), h: 0, y: 0, s: 1 }; return o; } if (!R || !A) return o;
  // größter Abstand des Rumpfs von der Achse in Höhe y, Richtung (dx, dz); weiter als max ist etwas anderes (Pferdehals, Fass vor dem Bauch)
  const strahl = (ox, y, oz, dx, dz, max = .2) => { let b = 0; for (const m of ['v', 't']) { const g = e[m]; if (!g) continue; const P = g.attributes.position.array, I = g.index.array; for (let i = 0; i < I.length; i += 3) { const K = []; for (let k = 0; k < 3; k++) { const a = I[i + k] * 3, c = I[i + (k + 1) % 3] * 3, u = P[a + 1] - y, v = P[c + 1] - y; if (u > 0 === v > 0) continue; const t = u / (u - v), X = P[a] + (P[c] - P[a]) * t - ox, Z = P[a + 2] + (P[c + 2] - P[a + 2]) * t - oz; K.push(X * dz - Z * dx, X * dx + Z * dz); } if (K.length < 4 || K[0] > 0 === K[2] > 0) continue; const d = K[1] + (K[3] - K[1]) * K[0] / (K[0] - K[2]); if (d > b && d < max) b = d; } } return b; };
  const cav = !!l2, cx = (R.p[0] + A.p[0]) / 2, cz = (R.p[2] + A.p[2]) / 2, ay = (R.p[1] + A.p[1]) / 2, dx = R.p[0] - A.p[0], dz = R.p[2] - A.p[2], hx = Math.hypot(dx, dz) / 2, yaw = -Math.atan2(dz, dx), sx = hx / .121, zwerg = cav && sx > 1.08 && ay < .7, gh = cav ? (!e.neu ? .74 : zwerg ? .85 : 1) : ay / .545, cs = Math.cos(yaw), sn = Math.sin(yaw);
  const mass = (y, x, z, max) => strahl(cx, ay + y * gh, cz, x * cs + z * sn, z * cs - x * sn, max), lage = (X, Y, Z, z0 = 0) => new THREE.Matrix4().makeTranslation(cx, ay, cz).multiply(T.makeRotationAxis(YA, yaw)).multiply(T.makeScale(X, Y, Z)).multiply(T.makeTranslation(0, -.495, z0)), fertig = (X, Y, Z, h, z0) => ({ m: lage(X, Y, Z, z0), h: cav ? h | LEGS & ~64 : h, y: ay, s: Y });
  const vorn = Math.max(mass(-.06, 0, 1), mass(-.1, 0, 1)) || .1, eigen = (q => { let m = 0; for (const k of ['v', 't']) if (q[k]) { const P = q[k].attributes.position.array; for (let i = 0; i < P.length; i += 3) if (Math.abs(P[i]) < .05 && Math.abs(P[i + 2]) < .05 && P[i + 1] < .1) m = Math.max(m, P[i + 1]); } return m; }), k = Math.max(eigen(R), eigen(A)) > .06 * gh ? 1.12 : 1;      // eigene Schulterplatten der Figur: das Stück sitzt darüber
  { const z = vorn / .099, zu = z > 1.26 * sx; o.plate = fertig(sx * (k > 1 ? 1.03 : 1), gh * k, zu ? sx * k : Math.max(z, sx * k), zu ? 64 : 0); }
  { const h = Math.max(mass(.025, 1, 0) / .098, mass(.025, 0, 1) / .079, mass(.025, .707, -.707) / .088) / sx, b = Math.max(mass(-.213, 1, 0) / .114, mass(-.213, 0, 1) / .1, mass(-.213, .707, .707) / .107) / sx, H = (h > 1.2 ? 128 : 0) | (cav || b > 1.17 ? 64 : 0), q = sx * Math.max(1, H & 128 ? 0 : h, H & 64 ? 0 : b); if (H !== 192) o.mail = fertig(q, gh, q, H); }
  // Umhang und Fahne rücken so weit nach hinten, dass sie über dem eigenen Mantel liegen; Köcher, Ranzen oder Schild auf dem Rücken: kein Umhang
  { const d = Math.max(0, ...[[-.06, .1], [-.1, .11], [-.13, .12], ...(cav ? [] : [[-.17, .134], [-.213, .148]])].flatMap(([y, z]) => [-.35, 0, .35].map(x => mass(y, x, -Math.sqrt(1 - x * x), .4) * Math.sqrt(1 - x * x) - z * gh))) + .004, zu = d > .062, b = .106 * sx + (zu ? 0 : d), f = vorn + .008, a = (f + b) / .212, z0 = (f - a * .106) / a; o.rang = fertig(sx, gh * (cav ? .74 : 1), a, zu ? 64 : 0, z0); const fahne = ['v', 't'].some(m => { const P = e[m]?.attributes.position.array || []; for (let i = 0; i < P.length; i += 3) if (P[i + 2] < cz - .07 && P[i + 1] > ay + .48) return true; }); /* trägt schon eine eigene Fahne */ if (!zu && !fahne) o.rf = fertig(sx, gh, 1, 0, -Math.max(0, mass(-.095, 0, -1, .4) - .092)); }
  if (l2 && Math.abs(l0.p[0] - .075) < .002 && Math.abs(l0.p[2] - .19) < .005 && Math.abs(l2.p[2] + .19) < .005) { const y = l0.p[1] - .36, g = y > .02 ? 1.05 : 1, s = strahl(0, .44 + y, .2 * g, 1, 0) / .109, vz = Math.max(...[.4, .43, .46].map(h => strahl(0, h + y, 0, 0, 1, .45))) / .289, hint = Math.max(strahl(0, .46 + y, -.215 * g, 1, 0), strahl(0, .5 + y, -.215 * g, 1, 0)); o.ross = { m: new THREE.Matrix4().makeTranslation(0, y * .9, 0).multiply(T.makeScale(Math.min(1.35, Math.max(g, s)), g, Math.min(1.22, Math.max(1, vz)))), h: hint > .131 * g ? 64 : 0, y: 0, s: 1 }; }
  return o;
}
// Kriegsschiff: Die Heckflagge steht auf der Mittellinie, wo das hinterste Stück des Rumpfs am höchsten ist. Gelotet wird auf die Flächen, sonst stünde sie auf fremden Fahnenstöcken
const HECK = new WeakMap();
export function heck(n) {
  const e = LIB[n]; if (!e) return null; let o = HECK.get(e); if (o) return o; const N = ['v', 't'].filter(m => e[m]).map(m => [e[m].attributes.position.array, e[m].index.array]); let z0 = 9, H = []; for (const [P] of N) for (let i = 0; i < P.length; i += 3) if (Math.abs(P[i]) < .25) z0 = Math.min(z0, P[i + 2]);
  for (const d of [.06, .12, .18, .25, .32, .4]) { const z = z0 + d; let y = -9; for (const [P, I] of N) for (let i = 0; i < I.length; i += 3) { const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, bx = P[b] - P[a], bz = P[b + 2] - P[a + 2], cx = P[c] - P[a], cz = P[c + 2] - P[a + 2], D = bx * cz - bz * cx; if (Math.abs(D) < 1e-7) continue; const x = .003 - P[a], q = z - P[a + 2], u = (x * cz - q * cx) / D, v = (bx * q - bz * x) / D; if (u >= 0 && v >= 0 && u + v <= 1) y = Math.max(y, P[a + 1] + u * (P[b + 1] - P[a + 1]) + v * (P[c + 1] - P[a + 1])); } if (y > -9) H.push([y, z]); }
  H.sort((a, b) => a[0] - b[0]); const grenz = (H[H.length >> 1]?.[0] ?? 0) + .5, [y, z] = H.filter(h => h[0] <= grenz).at(-1) || [.5, z0 + .1]; HECK.set(e, o = new THREE.Matrix4().makeTranslation(0, y, z)); return o;
}
const ART = { m: 'mail', p: 'plate', e: 'ele' }, art = m => ART[m[2]] || (m[3] === 'a' ? 'rang' : m[3] === 'f' ? 'rf' : 'ross');
// Ein neues Teil an der Figur n: Lage und ausgeblendete Gruppen, oder null
export function teilsitz(m, n, leicht) { const q = sitz(n)[art(m)]; return q ? { ...q, h: q.h | (leicht ? m[2] === 'p' ? 12 : 0 : 0) } : null; }
// Ein Stück anlegen: put(Modell, Lage, ausgeblendete Teile). hide wie bei der Figur; der Schnitt am Hals lässt Umhang und Fahnen stehen
export function dress(L, n, B, hide, put) {
  if (!L || !L.length) return; hide %= BLADE; const [dy, dz, gs, gh] = seat(n); for (const m of L) {
    if (LIB[m]?.neu && m[2] !== 'w') { const q = sitz(n)[art(m)]; if (!q) continue; let h = hide % 256 | q.h | (L.leicht && m[2] === 'p' ? 12 : 0), c = hide - hide % 256; if (c) { const wide = Math.floor(c / 1024) % 2; if (m[2] === 'r' && !wide) c = 0; else c = c % 2048 + 2048 * Math.round(((Math.floor(c / 2048) / 100 - q.y) / q.s + .495) * 100); if (m[3] === 'o' || m[2] === 'e') c = 0; } if ((h & ALL) !== ALL) put(m, M.multiplyMatrices(B, q.m), h + c); continue; }
    if (/^k_(ele|war)/.test(m)) { put(m, B, 0); continue; } const ross = m[2] === 'r' && m[3] === 'o'; M.copy(B); if (dy) M.multiply(T.makeTranslation(0, dy, dz)); if (gs !== 1) { if (ross) M.copy(B); else M.multiply(T.makeScale(gs, gh, gs)); } let h = hide; if (ross) h = 0; else { if (h > 255) { const wide = Math.floor(h / 1024) % 2; h = m[2] === 'r' && !wide ? h & 255 : h % 2048 + 2048 * Math.round((Math.floor(h / 2048) / 100 - dy) / gh * 100); } if (dy) h |= LEGS; } put(m, M, h);
  }
}
