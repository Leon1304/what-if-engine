// Ordentliches Einräumen (Taste „Aufräumen“): wo liegt welches Teil in einer Kiste / einem Fach?
// Reine Rechenfunktionen (auch in Node). Posen lokal: x quer, z nach vorn, y nach oben; Ursprung = Mitte der Grundfläche.
// Schlüssel wie in data.js: 'w:falcon', 'k:falcon', 'm:reddot', 'a:a9'.
import { footprint, CRATE_IN } from './data.js';

const GAP = .02;   // Luft zwischen Teilen (verhindert Ineinanderstecken nach dem Einräumen)
export function jit(i, k = 0) { let h = (i * 374761393 + k * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; h ^= h >>> 16; return ((h >>> 0) % 10000) / 10000 - .5; }

// Gemischte Ware: gleiche Arten zusammen, große zuerst; Reihen quer, dann nach hinten, dann Lagen.
// sizes (optional): echte Maße je Teil [{fx, fz, fh}] aus dem Modell – sonst Tabellenwerte aus data.js
export function pack(keys, area = CRATE_IN, sizes = null) {
  const FP = i => sizes?.[i] || footprint(keys[i]), AREA = i => { const f = FP(i); return -f.fx * f.fz; };
  const idx = keys.map((k, i) => i).sort((a, b) => (AREA(a) - AREA(b)) || (keys[a] < keys[b] ? -1 : keys[a] > keys[b] ? 1 : a - b));
  const out = new Array(keys.length);
  let x = 0, z = 0, y = 0, rowD = 0, layH = 0;
  for (const i of idx) {
    let f = FP(i), rot = 0;
    if (f.fx > area.w + 1e-6 && f.fx <= area.d) { f = { fx: f.fz, fz: f.fx, fh: f.fh }; rot = 1; }   // quer passt nicht → längs drehen
    if (f.fx > area.w + 1e-6 || f.fz > area.d + 1e-6) { out[i] = { x: 0, z: 0, y, ry: 0, side: false, over: true }; y = Infinity; continue; }   // passt gar nicht
    if (x + f.fx > area.w + 1e-6) { x = 0; z += rowD + GAP; rowD = 0; }
    if (z + f.fz > area.d + 1e-6) { z = 0; x = 0; y += layH + .004; layH = 0; rowD = 0; }
    out[i] = { x: -area.w / 2 + x + f.fx / 2, z: -area.d / 2 + z + f.fz / 2, y, ry: rot ? Math.PI / 2 : 0, side: footprint(keys[i]).fh < footprint(keys[i]).fz };
    x += f.fx + GAP; rowD = Math.max(rowD, f.fz); layH = Math.max(layH, f.fh);
  }
  return { poses: out, top: y + layH };
}
export const fits = (keys, area = CRATE_IN) => pack(keys, area).top <= area.h + .02;
// {schlüssel: anzahl} → flache Liste
export const expand = lines => lines.flatMap(l => Array(l.qty).fill(l.key));
