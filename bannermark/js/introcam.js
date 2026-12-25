// Gemeinsame Kamerafahrt von Startbild (intro.js, eigener Faden) und Spiel (main.js): beide rechnen aus derselben Uhrzeit dieselbe Stelle aus, dadurch liegen Papierkarte und Spielwelt beim Überblenden genau übereinander.
export const DIVE = 3.3, S = 10 / 144, MID = 72, now = () => performance.timeOrigin + performance.now();      // Sekunden Flug · Pergamenteinheiten je Meter · Mitte der Karte hinter dem Menü (96 Zellen zu 1,5 m)
const cl = v => Math.min(1, Math.max(0, v)); export const ease = v => { v = cl(v); return v * v * v * (v * (v * 6 - 15) + 10); };
// Kreisbahn des Menüs nach e Sekunden (main.js step)
export const orbit = (e, m = MID * 2) => { const a = e * .03 + .6; return [m / 2 + Math.cos(a) * m * .24, m / 2 + Math.sin(a) * m * .24]; };
// Ziel und Höhe der Spielkamera e Sekunden nach dem Eintauchen
export function dive(e) { const k = ease(e / DIVE), [x, z] = orbit(e); return { tx: MID + (x - MID) * k, tz: MID + (z - MID) * k, zoom: Math.exp(Math.log(128) + (Math.log(31) - Math.log(128)) * k) }; }
// Dieselbe Rechnung wie View._cam, umgerechnet auf das Pergament: [Ort, Blickpunkt]
export function onPaper(e) { const { tx, tz, zoom: z } = dive(e), p = (49 + cl((z - 16) / 60) * 9) * Math.PI / 180, x = (tx - MID) * S, y = (tz - MID) * S; return [[x, Math.sin(p) * z * 1.35 * S, y + Math.cos(p) * z * 1.35 * S], [x, 0, y]]; }
