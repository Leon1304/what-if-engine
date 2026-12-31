// Seehandel auf Karten ohne Landweg (M.apart: jedes Volk auf eigener Insel): Ab Minute 40, zugleich mit der Endphase, sind Holz und Gold dort meist abgebaut, und keine Seite kann
// die Partie mehr entscheiden. Also bringt jeder fertige Hafen jede Sekunde etwas Gold und Holz. Gilt für alle gleich, für Menschen wie Computergegner. Alles folgt aus der Uhr und den Gebäuden: kein eigener Zustand, alte Spielstände laden weiter.
// SEE: ab Minute, Gold und Holz je Hafen und Sekunde, höchstens so viele Häfen je Volk zählen
export const SEE = [40, 4, 2, 3];
export const seehandel = W => !!W.M.apart && !W.cfg.sand && W.t >= SEE[0] * 600;
export function seeSecond(W) {
  if (!seehandel(W)) return; if (W.t === SEE[0] * 600) W.ev.push(['seeh']);
  const n = new Array(W.P.length).fill(0); for (const b of W.B) if (b.t === 'harbor' && b.done && !b.dead && b.p >= 0 && W.P[b.p].alive && n[b.p] < SEE[3]) { const p = W.P[b.p]; n[b.p]++; p.res[2] += SEE[1]; p.sum.got[2] += SEE[1]; p.res[1] += SEE[2]; p.sum.got[1] += SEE[2]; }
}
