// Baustellen und Schornsteine, nur Bild (liest W, ändert nichts).
// Gerüst: Stangen, Riegel, Bretterlagen, Streben und Leiter wachsen mit dem Bau; große Bauten bekommen einen Tretradkran, mittlere einen Galgen mit Seil. Ist der Bau fertig, wird das Gerüst
// in gut 2,5 s von oben nach unten abgebaut (Geländer, Bohlen, Riegel, dann die Stangen, die Leiter zuletzt), der Kran wird umgelegt; kaum Staub.
// Schornsteine: dünner Rauch aus Wohnhäusern und Werkstätten, nicht überall zugleich, abends und im Winter etwas mehr. Harte Obergrenze je Bild, reine Funktion der Zeit.
import * as THREE from 'three';
import { C, BUILDINGS, baseLook } from './data.js'; import { LIB } from './assets.js'; import { hash } from './num.js'; import { J } from './figs.js'; import { deck } from './pose.js';
const V = new THREE.Vector3(), V2 = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), S = new THREE.Vector3(), X1 = new THREE.Vector3(1, 0, 0), M1 = new THREE.Matrix4(), WHITE = new THREE.Color(1, 1, 1), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), ease = t => t * t * (3 - 2 * t);
const BARK = 0x6b4a2e, WOOD = 0x8d6239, WOOD2 = 0xa87a48, CUT = 0xc9a06a, CUT2 = 0xb38b58, ROPE = 0xd9c79a, IRON = 0x4a4a4e, STONE = 0xb3aa9c, STONE2 = 0x9a938a;
// ---------- Bauteile als Netze (Holz bekommt die Fotolage 8 wie die Modelle aus Blender) ----------
function geo(F) {
  let n = 0, k = 0; for (const [P] of F) { n += P.length; k += (P.length - 2) * 3; } const pos = new Float32Array(n * 3), col = new Uint8Array(n * 4), ix = new Uint16Array(k); let a = 0, b = 0;
  for (const [P, h, lay] of F) { for (let i = 0; i < P.length; i++) { pos.set(P[i], (a + i) * 3); col.set([(h >> 16) & 255, (h >> 8) & 255, h & 255, lay ?? 8], (a + i) * 4); } for (let i = 1; i < P.length - 1; i++) { ix[b++] = a; ix[b++] = a + i; ix[b++] = a + i + 1; } a += P.length; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 4, true)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
}
const box = (x0, y0, z0, x1, y1, z1, c, lay) => [[[[x0, y1, z0], [x0, y1, z1], [x1, y1, z1], [x1, y1, z0]], c, lay], [[[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]], c, lay], [[[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]], c, lay], [[[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]], c, lay], [[[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], c, lay], [[[x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [x1, y0, z0]], c, lay]];
const prism = (r, n, y0, y1, c, ox = 0, oz = 0) => { const F = [], P = i => [ox + Math.cos(i / n * 6.2832) * r, oz + Math.sin(i / n * 6.2832) * r]; for (let i = 0; i < n; i++) { const [a, b] = P(i), [e, f] = P(i + 1); F.push([[[a, y0, b], [a, y1, b], [e, y1, f], [e, y0, f]], c]); F.push([[[ox, y1, oz], [e, y1, f], [a, y1, b]], c]); } return F; };
// Rad in der x-y-Ebene, Achse z: zwei Kränze aus Latten, Speichen, Achse, Trittbretter
const wheel = () => { const F = [], R = .56, n = 12; for (const z of [-.2, .2]) for (let i = 0; i < n; i++) { const a = i / n * 6.2832, b = (i + 1) / n * 6.2832, p = [Math.cos(a) * R, Math.sin(a) * R], q = [Math.cos(b) * R, Math.sin(b) * R], o = .035; F.push([[[p[0], p[1], z - o], [q[0], q[1], z - o], [q[0], q[1], z + o], [p[0], p[1], z + o]], WOOD]); F.push([[[p[0], p[1], z + o], [q[0], q[1], z + o], [q[0] * .9, q[1] * .9, z + o], [p[0] * .9, p[1] * .9, z + o]], WOOD2]); F.push([[[p[0] * .9, p[1] * .9, z - o], [q[0] * .9, q[1] * .9, z - o], [q[0], q[1], z - o], [p[0], p[1], z - o]], WOOD2]); F.push([[[p[0] * .9, p[1] * .9, z + o], [q[0] * .9, q[1] * .9, z + o], [q[0] * .9, q[1] * .9, z - o], [p[0] * .9, p[1] * .9, z - o]], WOOD]); }
  for (let i = 0; i < 4; i++) { const a = i / 4 * 3.1416; for (const z of [-.2, .2]) { const c = Math.cos(a), s = Math.sin(a), w = .025, P = [[-c * R - s * w, -s * R + c * w, z], [c * R - s * w, s * R + c * w, z], [c * R + s * w, s * R - c * w, z], [-c * R + s * w, -s * R - c * w, z]]; F.push([P, BARK], [[...P].reverse(), BARK]); } } for (let i = 0; i < 8; i++) { const a = i / 8 * 6.2832; F.push(...box(Math.cos(a) * R - .03, Math.sin(a) * R - .03, -.22, Math.cos(a) * R + .03, Math.sin(a) * R + .03, .22, CUT)); } F.push(...box(-.04, -.04, -.32, .04, .04, .32, IRON, 0)); return F; };
function kit() {
  if (LIB.x_pole0) return; const put = (n, F, top = 1) => { LIB[n] = { name: n, v: geo(F), parts: [], smoke: [], fire: [], top }; };
  put('x_pole0', prism(.034, 5, 0, 1, BARK)); put('x_pole1', prism(.032, 5, 0, 1, WOOD));                                                    // Stangen, 1 m hoch
  put('x_bar0', box(-.5, -.019, -.019, .5, .019, .019, WOOD2)); put('x_bar1', box(-.5, -.017, -.017, .5, .017, .017, WOOD));                // Riegel und Streben, 1 m lang entlang x
  put('x_deck0', [...box(-.5, -.012, -.11, .5, .012, -.006, CUT), ...box(-.5, -.012, .005, .5, .012, .11, CUT2)]); put('x_deck1', [...box(-.5, -.012, -.11, .5, .012, -.006, CUT2), ...box(-.5, -.012, .005, .5, .012, .11, 0xd4ad78)]);   // zwei Bohlen nebeneinander
  put('x_rope', box(-.007, -1, -.007, .007, 0, .007, ROPE, 0)); put('x_ladder', [...box(-.13, 0, -.016, -.1, 1, .016, WOOD), ...box(.1, 0, -.016, .13, 1, .016, WOOD), ...[.12, .37, .62, .87].flatMap(y => box(-.1, y, -.012, .1, y + .024, .012, WOOD2))]);
  put('x_stone', [...box(-.2, 0, -.15, .2, .26, .15, STONE), ...box(-.21, .1, -.155, .21, .14, .155, 0x7d766c), ...box(-.02, .26, -.02, .02, .34, .02, ROPE, 0)]); put('x_beams', [...box(-.55, 0, -.13, .55, .09, -.04, WOOD), ...box(-.6, 0, -.03, .5, .09, .06, BARK), ...box(-.5, .09, -.085, .6, .17, .005, WOOD2), ...box(-.02, .17, -.02, .02, .25, .02, ROPE, 0)]);
  put('x_wheel', wheel()); put('x_block', [...box(-.05, -.07, -.04, .05, .05, .04, IRON, 0), ...box(-.012, -.1, -.012, .012, -.07, .012, IRON, 0)]);
}
// Grundriss des eigentlichen Hauses (ohne flachen Hof): Rechteck aller Punkte über Brusthöhe
const BODY = new Map(); function body(n) {
  let o = BODY.get(n); if (o) return o; const e = LIB[n], lim = Math.min(.5, e.top * .3); let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9;
  for (const p of [e, ...(e.parts || [])]) { const off = p === e ? [0, 0, 0] : p.p; for (const k of ['v', 't', 'g']) { const a = p[k]?.attributes.position.array; if (!a) continue; for (let i = 0; i < a.length; i += 3) { if (a[i + 1] + off[1] < lim) continue; const x = a[i] + off[0], z = a[i + 2] + off[2]; if (x < x0) x0 = x; if (x > x1) x1 = x; if (z < z0) z0 = z; if (z > z1) z1 = z; } } }
  if (x0 > x1) { x0 = z0 = -.6; x1 = z1 = .6; } BODY.set(n, o = { x0, x1, z0, z1 }); return o;
}
// Stück vom Gerüst: Name, Matrix im Modellraum des Hauses
function bar(L, n, a, b, w = 1) { V.subVectors(b, a); const l = V.length(); if (l < .01) return; Q.setFromUnitVectors(X1, V.divideScalar(l)); L.push([n, new THREE.Matrix4().compose(V2.addVectors(a, b).multiplyScalar(.5), Q, S.set(l, w, w))]); }
function pole(L, n, x, y0, y1, z, w = 1) { L.push([n, new THREE.Matrix4().compose(V.set(x, y0, z), Q.identity(), S.set(w, y1 - y0, w))]); }
const P0 = new THREE.Vector3(), P1 = new THREE.Vector3();
// Gerüst um den Grundriss bis kurz über die Bauhöhe: Stangen alle ~1,45 m, je Lage Riegel außen, Bohlen zum Haus hin, Streben, oben ein Geländer, vorn eine Leiter
function build(b, n, hs, low) {
  const [w, h] = b.r & 1 ? [b.h, b.w] : [b.w, b.h], pw = w * C / 2, pd = h * C / 2, B = body(n), g = .3, x0 = Math.max(B.x0 - g, -pw - .12), x1 = Math.min(B.x1 + g, pw + .12), z0 = Math.max(B.z0 - g, -pd - .12), z1 = Math.min(B.z1 + g, pd + .12), L = [], id = b.id;
  const nx = Math.max(1, Math.round((x1 - x0) / 1.45)), nz = Math.max(1, Math.round((z1 - z0) / 1.45)), XS = Array.from({ length: nx + 1 }, (_, i) => x0 + (x1 - x0) * i / nx), ZS = Array.from({ length: nz + 1 }, (_, i) => z0 + (z1 - z0) * i / nz);
  const lv = []; for (let y = .82; y <= hs - .22; y += .82) lv.push(y); const ph = hs + .16, rail = lv.length && lv[lv.length - 1] + .44 <= hs + .2 ? lv[lv.length - 1] + .44 : 0;
  // Ring der Stangen: [x, z, Richtung nach innen (nx, nz)]
  const ring = []; for (const x of XS) { ring.push([x, z1, 0, -1]); ring.push([x, z0, 0, 1]); } for (const z of ZS.slice(1, -1)) { ring.push([x1, z, -1, 0]); ring.push([x0, z, 1, 0]); }
  ring.forEach(([x, z], i) => pole(L, 'x_pole' + (hash(id, i) < .5 ? 0 : 1), x + (hash(id, i, 1) - .5) * .03, -.05, ph * (.97 + hash(id, i, 2) * .06), z + (hash(id, i, 3) - .5) * .03));
  const side = (k, y, top, a, c, ins) => { // eine Seite einer Lage: Riegel außen, Bohlen innen davor, Querhölzer
    P0.set(a[0], y, a[1]); P1.set(c[0], y, c[1]); bar(L, 'x_bar' + (k & 1), P0, P1); const len = P0.distanceTo(P1), m = low ? 1 : Math.max(1, Math.round(len / 1.5)); if (top) for (let i = 0; i < m; i++) { const u0 = i / m, u1 = (i + 1) / m, j = hash(id, k * 31 + i, 5); P0.set(a[0] + (c[0] - a[0]) * u0 + ins[0] * .17, y + .032 + (i & 1) * .004, a[1] + (c[1] - a[1]) * u0 + ins[1] * .17); P1.set(a[0] + (c[0] - a[0]) * u1 + ins[0] * .17, P0.y, a[1] + (c[1] - a[1]) * u1 + ins[1] * .17); V.subVectors(P1, P0); const l = V.length() + .12; Q.setFromUnitVectors(X1, V.divideScalar(l - .12)).multiply(new THREE.Quaternion().setFromAxisAngle(V.set(0, 1, 0), (j - .5) * .03)); L.push(['x_deck' + (j < .5 ? 0 : 1), new THREE.Matrix4().compose(V2.addVectors(P0, P1).multiplyScalar(.5), Q, S.set(l, 1, 1))]); }
    if (!low && top) for (let i = 0; i <= m; i++) { const u = i / m; P0.set(a[0] + (c[0] - a[0]) * u, y - .03, a[1] + (c[1] - a[1]) * u); P1.set(P0.x + ins[0] * .36, y - .03, P0.z + ins[1] * .36); bar(L, 'x_bar1', P0, P1, .9); } };
  lv.forEach((y, k) => { const top = k >= lv.length - 2; side(k, y, top, [x0, z1], [x1, z1], [0, -1]); side(k + 1, y, top, [x1, z0], [x0, z0], [0, 1]); side(k + 2, y, top, [x1, z1], [x1, z0], [-1, 0]); side(k + 3, y, top, [x0, z0], [x0, z1], [1, 0]);     // Bohlen nur auf den zwei obersten Lagen, darunter nur Riegel
    const yb = k ? lv[k - 1] : .06; for (const [A, Bv] of [[[x0, z1], [x1, z1]], [[x1, z0], [x0, z0]], [[x1, z1], [x1, z0]], [[x0, z0], [x0, z1]]]) { const cnt = Math.max(1, Math.round(Math.hypot(Bv[0] - A[0], Bv[1] - A[1]) / 1.45)), i = (k + Math.round(hash(id, k, 7) * 3)) % cnt, u0 = i / cnt, u1 = (i + 1) / cnt, f = (k & 1) ? [u1, u0] : [u0, u1]; P0.set(A[0] + (Bv[0] - A[0]) * f[0], yb, A[1] + (Bv[1] - A[1]) * f[0]); P1.set(A[0] + (Bv[0] - A[0]) * f[1], y, A[1] + (Bv[1] - A[1]) * f[1]); bar(L, 'x_bar1', P0, P1, .85); } });
  if (rail) for (const [A, Bv] of [[[x0, z1], [x1, z1]], [[x1, z0], [x0, z0]], [[x1, z1], [x1, z0]], [[x0, z0], [x0, z1]]]) { P0.set(A[0], rail, A[1]); P1.set(Bv[0], rail, Bv[1]); bar(L, 'x_bar0', P0, P1, .8); }
  if (lv.length) { const yt = lv[lv.length - 1] + .05, lx = x0 + (x1 - x0) * (.3 + hash(id, 9) * .4), lz = z1 + .02, k = Math.max(1, Math.ceil(yt / 1.3)), ln = Math.hypot(yt, .32), tilt = Math.atan2(.32, yt); for (let i = 0; i < k; i++) { const f = i / k, y = yt * f, m = new THREE.Matrix4().compose(V.set(lx, y + .03, lz + .32 * (1 - f)), Q.setFromEuler(E.set(-tilt, 0, 0)), S.set(1, ln / k, 1)); L.push(['x_ladder', m]); } }
  return { L, x0, x1, z0, z1, ph };
}
// Kran: groß = Tretradkran an einer Ecke, der Ausleger schwenkt langsam, die Last steigt am Seil; mittel = Galgen mit Seil und Last. Alles aus der Zeit t
const foot = (b, G) => [hash(b.id, 11) < .5 ? G.x1 + .55 : G.x0 - .55, hash(b.id, 12) < .5 ? G.z1 * .4 : G.z0 * .4];      // Fuß des Krans neben dem Gerüst
// T: Lage beim Umlegen (vor die Matrix gesetzt), f: wie weit der Ausleger zum Abbau an den Mast heruntergeklappt ist (0–1), die Last liegt dann am Boden
function crane(v, b, s, G, M, t, T, f = 0) {
  const big = Math.max(b.w, b.h) >= 4, id = b.id, out = [], push = (n, m) => out.push([n, m]); if (Math.max(b.w, b.h) < 3) return out;
  const [cx, cz] = foot(b, G), H = G.ph + (big ? 1.25 : .75), toIn = Math.atan2(-cz, -cx);
  if (big) {
    pole0(push, 'x_pole0', cx, -.05, H, cz, 1.9); const sl = toIn + Math.sin(t * .13 + id) * .42, cyc = (t * .09 + hash(id, 13)) % 1, up = lift(cyc), held = cyc < .6, Lj = Math.min(3.3, Math.max(G.x1 - G.x0, G.z1 - G.z0) * .55 + .9), jy = H - .1, Lr = Lj * 1.0333, el = .2543 - f * (.2543 + Math.asin(Math.min(1, (jy - .4) / Lr))), hc = Math.cos(el) * Lr, tx = cx + Math.cos(sl) * hc, tz = cz + Math.sin(sl) * hc, ty = jy + Math.sin(el) * Lr;
    P0.set(cx, jy, cz); P1.set(tx, ty, tz); bar2(push, 'x_bar0', P0, P1, 2.2); P0.set(cx, H - .9, cz); bar2(push, 'x_bar1', P0, V2.set(cx + Math.cos(sl) * hc * .5, jy + (ty - jy) * .5, cz + Math.sin(sl) * hc * .5), 1.3);
    for (const k of [-1, 1]) { const a = toIn + 1.5708 * k + .6; P0.set(cx + Math.cos(a) * .7, 0, cz + Math.sin(a) * .7); bar2(push, 'x_bar1', P0, V2.set(cx, 1.1, cz), 1.6); }
    const ly = f ? .25 : .25 + up * (G.ph - .3), rope = ty - ly - .3, sw = Math.sin(t * 1.7 + id) * .035; push('x_block', M1.compose(V.set(tx, ty - .02, tz), Q.identity(), S.set(1, 1, 1)).clone()); push('x_rope', M1.compose(V.set(tx, ty - .1, tz), Q.setFromEuler(E.set(sw, 0, sw * .6)), S.set(1, Math.max(.1, rope), 1)).clone());
    if (held && !f) push(hash(id, Math.floor(t * .09 + hash(id, 13)), 2) < .5 ? 'x_stone' : 'x_beams', M1.compose(V.set(tx + Math.sin(sw) * rope * .6, ly, tz + Math.sin(sw * .6) * rope * .6), Q.setFromAxisAngle(V2.set(0, 1, 0), sl + Math.sin(t * .5) * .15), S.set(1, 1, 1)).clone());
    const wa = toIn + 1.5708, wx = cx + Math.cos(wa) * .55, wz = cz + Math.sin(wa) * .55; push('x_wheel', M1.compose(V.set(wx, .62, wz), Q.setFromEuler(E.set(0, -wa, -up * 6.2832, 'YXZ')), S.set(1, 1, 1)).clone()); P0.set(wx, .62, wz); bar2(push, 'x_rope', P0, V2.set(cx, H * .55, cz), 1);
  } else {
    const ax = cx * .82, az = cz, top = G.ph + .6; P0.set(ax + Math.cos(toIn + 3.1416) * .25, -.05, az + Math.sin(toIn + 3.1416) * .25); P1.set(ax + Math.cos(toIn) * .55, top, az + Math.sin(toIn) * .55); bar2(push, 'x_bar0', P0, P1, 2); const cyc = (t * .11 + hash(id, 13)) % 1, ly = .2 + lift(cyc) * (G.ph - .5), rope = top - ly - .25, sw = Math.sin(t * 1.9 + id) * .04;
    push('x_block', M1.compose(P1, Q.identity(), S.set(1, 1, 1)).clone()); push('x_rope', M1.compose(V.set(P1.x, top - .08, P1.z), Q.setFromEuler(E.set(sw, 0, 0)), S.set(1, Math.max(.1, rope), 1)).clone()); if (cyc < .6) push('x_stone', M1.compose(V.set(P1.x, ly, P1.z + Math.sin(sw) * rope * .6), Q.setFromAxisAngle(V2.set(0, 1, 0), toIn), S.set(.8, .8, .8)).clone());
    P0.set(ax + Math.cos(toIn + 3.1416) * .25, .3, az + Math.sin(toIn + 3.1416) * .25); P1.set(P0.x + Math.cos(toIn + 2.4) * .8, 0, P0.z + Math.sin(toIn + 2.4) * .8); bar2(push, 'x_rope', P1, V2.set(ax + Math.cos(toIn) * .5, top - .05, az + Math.sin(toIn) * .5), 1);
  }
  for (const [n, m] of out) { if (T) m.premultiply(T); v.put(n, m.premultiply(M), WHITE, 0, 0, id); }
  return out;
}
const lift = c => c < .55 ? ease(c / .55) : c < .65 ? 1 : 1 - ease((c - .65) / .35);     // Last hoch, oben absetzen, leerer Haken wieder hinunter
function pole0(push, n, x, y0, y1, z, w) { push(n, new THREE.Matrix4().compose(V.set(x, y0, z), Q.identity(), S.set(w, y1 - y0, w))); }
function bar2(push, n, a, b, w) { const d = new THREE.Vector3().subVectors(b, a), l = d.length(); if (l < .01) return; if (n === 'x_rope') { Q.setFromUnitVectors(V.set(0, -1, 0), d.divideScalar(l)); push(n, new THREE.Matrix4().compose(a, Q, S.set(w, l, w))); return; } Q.setFromUnitVectors(X1, d.divideScalar(l)); push(n, new THREE.Matrix4().compose(new THREE.Vector3().addVectors(a, b).multiplyScalar(.5), Q, S.set(l, w, w))); }
// Je Bild für eine Baustelle: Gerüst passend zur Bauhöhe (zwischengespeichert, bis sich die Höhe merklich ändert), Kran in Bewegung
export function scaffold(v, b, s, n, M, top, pr, t) {
  kit(); const hs = Math.min(top + .15, top * pr + .72); if (pr < .02) return; const key = Math.round(hs * 4) + '|' + n + '|' + b.r; if (s.sc?.k !== key) { const G = build(b, n, hs, v.o.low); s.sc = { k: key, ...G, M: M.clone() }; } else s.sc.M.copy(M);
  J.fill(0); const G = s.sc; G.seen = t; for (const [q, m] of G.L) v.put(q, M1.multiplyMatrices(M, m), WHITE, 0, 0, b.id); crane(v, b, s, G, M, t, null);
}
// Fertig: sichtbarer Abbau von oben nach unten. Jedes Teil hat einen Zeitpunkt: Geländer, Bohlen, Riegel und Streben je nach Höhe (oben zuerst), dann die Stangen,
// zuletzt die Leiter. Ein Brett oder Riegel kippt etwas nach außen und fällt zu Boden (unten schrumpft es weg), eine Stange neigt sich nach außen und wird von oben her
// kürzer, die Leiter kippt um ihren Fuß vom Gerüst weg.
// Der Kran klappt den Ausleger an den Mast und wird um seinen Fuß nach außen umgelegt (ein kleiner Staubhauch, wo er aufliegt). War das Gerüst eben nicht zu sehen, ist es gleich weg.
export const STRIKE = { fall: .45, end: 2.6 };
const AX = new THREE.Vector3(), PV = new THREE.Vector3(), M3 = new THREE.Matrix4(), M4 = new THREE.Matrix4(), QK = new THREE.Quaternion();
function order(G, id) {
  let top = .1, lad = null; for (const [n, m] of G.L) { top = Math.max(top, m.elements[13]); if (n === 'x_ladder' && (!lad || m.elements[13] < lad[1])) lad = [m.elements[12], m.elements[13], m.elements[14]]; }
  return G.L.map(([n, m], i) => { const e = m.elements, up = n.startsWith('x_pole') || n === 'x_ladder', j = hash(id, i, 21), l = Math.hypot(e[12], e[14]) || 1, [ox, oz] = n === 'x_ladder' ? [0, 1] : [e[12] / l, e[14] / l];
    return { t0: n === 'x_ladder' ? 1.95 : up ? 1.4 + j * .4 : (1 - e[13] / top) * 1.25 + j * .12, up, lad: n === 'x_ladder', ox, oz, p: n === 'x_ladder' ? lad : [e[12], e[13], e[14]], tip: .55 + j * .4 }; });
}
// Lage eines Teils k ∈ [0, 1) seines Falls (Modellraum des Hauses) → Matrix T, die vor m gesetzt wird
function fall(T, o, k) {
  const sc = k > .65 ? 1 - (k - .65) / .35 : 1, [x, y, z] = o.p; AX.set(o.oz, 0, -o.ox); PV.set(x, y, z);      // Achse waagrecht quer zur Richtung nach außen: das obere Ende geht nach außen
  if (o.lad) { QK.setFromAxisAngle(AX, ease(Math.min(1, k / .8)) * 1.1); S.set(sc, sc, sc); }      // die Leiter kippt vom Gerüst weg
  else if (o.up) { QK.setFromAxisAngle(AX, ease(Math.min(1, k / .6)) * .3); S.set(1, 1 - ease(k), 1); }      // eine Stange neigt sich und wird von oben her kürzer (Stück für Stück herausgenommen)
  else { QK.setFromAxisAngle(AX, k * o.tip); PV.set(x + o.ox * .3 * k, y - (y + .02) * k * k, z + o.oz * .3 * k); S.set(sc, sc, sc); }      // Brett oder Riegel kippt nach außen und fällt
  return T.compose(PV, QK, S).multiply(M4.makeTranslation(-x, -y, -z));
}
export function strike(v, b, s, t) {
  const G = s.sc; if (!G) return; if (G.end == null) { if (t - G.seen > .3) { s.sc = null; return; } G.end = t; G.O = order(G, b.id); }     // war es eben noch zu sehen, wird es abgebaut; sonst ist es einfach weg
  const a = t - G.end; if (a >= STRIKE.end || a < 0) { s.sc = null; return; } J.fill(0);
  G.L.forEach(([q, m], i) => { const o = G.O[i], k = (a - o.t0) / STRIKE.fall; if (k >= 1) return; v.put(q, k <= 0 ? M1.multiplyMatrices(G.M, m) : M1.multiplyMatrices(G.M, fall(M3, o, k)).multiply(m), WHITE, 0, 0, b.id); });
  // Kran: erst den Ausleger an den Mast klappen (0,2–1 s), dann nach außen umlegen (0,9–1,9 s), dann schrumpft er weg
  if (Math.max(b.w, b.h) < 3) return; const [cx, cz] = foot(b, G), l = Math.hypot(cx, cz) || 1, f = ease(Math.min(1, Math.max(0, (a - .2) / .8))), k = Math.min(1, Math.max(0, (a - .9) / 1.4)), lay = ease(Math.min(1, k / .72)) * 1.4, sc = k > .72 ? 1 - (k - .72) / .28 : 1;
  if (k >= 1) return; AX.set(cz / l, 0, -cx / l); QK.setFromAxisAngle(AX, lay); M3.compose(PV.set(cx, 0, cz), QK, S.set(sc, sc, sc)).multiply(M4.makeTranslation(-cx, 0, -cz)); crane(v, b, s, G, G.M, G.end, M3, f);
  if (k > .72 && !G.puff) { G.puff = 1; const H = G.ph + 1; PV.set(cx + cx / l * H * .9, 0, cz + cz / l * H * .9).applyMatrix4(G.M); v.fx.dust(PV.x, PV.y, PV.z, .3, 3, 0xd8c8a8, .45, .4); }      // ein kleiner Hauch, wo die Spitze aufliegt
}
// ---------- Schornsteine ----------
// Wo raucht es? Erst die Schornsteinmarke aus Blender, sonst der höchste Punkt des Dachs (zum Giebel hin versetzt, wie ein Kamin am First)
const CHIM = new Map(); function vent(n, w, h) {
  if (CHIM.has(n)) return CHIM.get(n); const e = LIB[n]; let o = null; if (e?.smoke?.length) o = e.smoke[0].slice(0, 3);
  else if (e) { let top = 0; const P = []; for (let j = 0; j <= 6; j++) for (let i = 0; i <= 6; i++) { const x = (i / 6 - .5) * w * .74, z = (j / 6 - .5) * h * .74, y = deck(n, x, z); P.push([x, y, z]); top = Math.max(top, y); } const hi = P.filter(p => p[1] > top * .94); hi.sort((a, b) => Math.abs(b[0]) + Math.abs(b[2]) * .5 - Math.abs(a[0]) - Math.abs(a[2]) * .5); const q = hi[Math.min(hi.length - 1, 1)]; if (q && top > .5) o = [q[0] * .8, deck(n, q[0] * .8, q[2]) + .04, q[2]]; }
  CHIM.set(n, o); return o;
}
const CV = new THREE.Vector3(), KIND = { house: 0, smithy: 1, powdermill: 1, tavern: 2, hall: 2 };
// Kandidat sammeln (aus _buildings); gezeichnet wird in chimneys()
export function chimney(v, b, s, e) { const k = KIND[b.t] ?? (e.smoke?.length && b.w > 1 ? 1 : -1); if (k < 0) return; const q = vent(s.n, b.w * C, b.h * C); if (!q) return; v._rot(b, q[0], q[2], CV); (v._chim ||= []).push({ x: CV.x, y: s.y + q[1], z: CV.z, k, id: b.id, d: Math.abs(b.cx - v.tx) + Math.abs(b.cy - v.tz) }); }
// Wie oft brennt ein Feuer: Wohnhaus morgens und abends, Werkstatt tagsüber, Wirtshaus und Halle bis in die Nacht; im Winter öfter
function want(k, h, cold) { const morn = h > .2 && h < .34, day = h >= .34 && h < .7, eve = h >= .7 && h < .88; const p = k === 0 ? (morn ? .55 : day ? .18 : eve ? .75 : .32) : k === 1 ? (morn ? .5 : day ? .72 : eve ? .5 : .12) : (morn ? .45 : day ? .45 : eve ? .85 : .55); return Math.min(.95, p + cold * (k === 1 ? .1 : .25)); }
const GC = new THREE.Color(0xdcd8d0), GREY = [GC.r, GC.g, GC.b], GW = new THREE.Color(0x9c9fa6), GREYW = [GW.r, GW.g, GW.b];     // im Schnee etwas dunkler, sonst verschwindet der Rauch vor Weiß
export function chimneys(v) {
  const L = v._chim; if (!L?.length) return; v._chim = []; const fx = v.fx, t = fx.t, h = v.light?.hour ?? .45, cold = baseLook(v.W.cfg.look) === 2 ? 1 : 0, eve = h >= .7 && h < .9 ? 1 : 0, cap = v.o.low ? 8 : 24, n = v.o.low ? 3 : 6, P = 9, [wx, wz] = fx.wind, rain = v.light?.gloom || 0;
  L.sort((a, b) => a.d - b.d); let shown = 0;
  for (const q of L) {
    if (shown >= cap) break; const p = want(q.k, h, cold), sd = hash(q.id, 41), win = 38 + sd * 24, base = (q.k === 1 ? .7 : .6) * (1 + cold * .25 + eve * .15) * (1 - rain * .3), sz = (q.k === 1 ? 1.15 : 1) * (1 + cold * .12 + eve * .1); let any = 0;
    for (let i = 0; i < n; i++) {
      const vv = t / P + i / n + sd * 7.1, u = vv - Math.floor(vv), tb = t - u * P, wv = (tb + sd * 97) / win, f = wv - Math.floor(wv), on = hash(q.id, Math.floor(wv), 43) < p ? Math.min(1, f * 8, (1 - f) * 8) : 0; if (on <= 0) continue; any = 1;
      const w = Math.floor(vv) * 7.3 + i * 3.1 + q.id, k = u * u, a = base * on * Math.min(1, u * 14) * (1 - u) * (1 - u * .3);
      fx.put(q.x + k * wx * 2.4 + Math.sin(w) * .05 + Math.sin(u * 4 + w) * .06 * u, q.y + u * 2.4, q.z + k * wz * 2.4 + Math.cos(w * 1.7) * .05, (.1 + u * .56) * sz, cold ? GREYW : GREY, a, w + u * .7, (w | 0) & 3, 0);
    }
    if (any) shown++;
  }
}
