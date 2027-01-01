// Gemeinsame Kamerafahrt von Startbild (intro.js, eigener Faden) und Spiel (main.js, startszene.js): beide rechnen aus derselben Uhrzeit dieselbe Stelle aus, dadurch liegen Kriegstisch und Spielwelt beim Überblenden genau übereinander.
// Eine Lage ist { x, y, z: Blickpunkt in Metern (y über dem Boden), d: Abstand, p: Neigung, a: Drehung (Bogenmaß) }. Öffnungswinkel immer 30°.
export const DIVE = 3.3, S = 10 / 144, MID = 72, now = () => performance.timeOrigin + performance.now();      // Sekunden Flug · Pergamenteinheiten je Meter · Mitte der Karte hinter dem Menü (96 Zellen zu 1,5 m)
const cl = v => Math.min(1, Math.max(0, v)), R = Math.PI / 180, mix = (a, b, k) => a + (b - a) * k; export const ease = v => { v = cl(v); return v * v * v * (v * (v * 6 - 15) + 10); };
// Ruhelage hinter dem Menü: quer steht das Dorf rechts neben dem Banner, hochkant darunter. asp = Breite durch Höhe des Bildes, e = Sekunden: die Kamera schwebt kaum merklich
const QUER = { x: 72.4, y: 2.2, z: 67, d: 25.5, p: 8.4, a: 3 }, HOCH = { x: 76.6, y: 5.9, z: 68, d: 37, p: 10, a: 1 };
export function ruhe(e, asp = 1.6) { const k = cl((asp - .62) / .75), q = n => mix(HOCH[n], QUER[n], k), w = Math.max(0, asp - 1.68) * 3.2; return { x: q('x') - w * .55 + Math.sin(e * .07) * .55, y: q('y'), z: q('z'), d: q('d') - Math.sin(e * .045) * .8, p: (q('p') + Math.sin(e * .06 + 1) * .35) * R, a: (q('a') + Math.sin(e * .05) * 1.7) * R }; }
// Lage e Sekunden nach dem Eintauchen: von hoch über der Karte hinab ins Dorf, erst sinkt die Kamera, dann richtet sie sich auf
export function dive(e, asp) { const k = ease(e / DIVE), q = ruhe(e, asp), h = k * k; return { x: mix(MID, q.x, k), y: q.y * h, z: mix(MID, q.z, k), d: Math.exp(mix(Math.log(172.8), Math.log(q.d), k)), p: mix(58 * R, q.p, h), a: q.a * h }; }
// Ort der Kamera zu einer Lage
export const ort = q => [q.x + Math.sin(q.a) * Math.cos(q.p) * q.d, q.y + Math.sin(q.p) * q.d, q.z + Math.cos(q.a) * Math.cos(q.p) * q.d];
// Dasselbe auf dem Pergament: [Ort, Blickpunkt]
export function onPaper(e, asp) { const q = dive(e, asp), o = ort(q); return [[(o[0] - MID) * S, o[1] * S, (o[2] - MID) * S], [(q.x - MID) * S, q.y * S, (q.z - MID) * S]]; }
