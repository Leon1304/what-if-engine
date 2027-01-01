// Seehandel auf Karten ohne Landweg (M.apart: jedes Volk auf eigener Insel): Ab Minute 40, zugleich mit der Endphase, sind Holz und Gold dort meist abgebaut, und keine Seite kann
// die Partie mehr entscheiden. Also bringt jeder fertige Hafen jede Sekunde etwas Gold und Holz. Gilt für alle gleich, für Menschen wie Computergegner. Alles folgt aus der Uhr und den Gebäuden: kein eigener Zustand, alte Spielstände laden weiter.
// SEE: ab Minute, Gold und Holz je Hafen und Sekunde, höchstens so viele Häfen je Volk zählen
export const SEE = [40, 4, 2, 3];
export const seehandel = W => !!W.M.apart && !W.cfg.sand && W.t >= SEE[0] * 600;
export function seeSecond(W) {
  if (!seehandel(W)) return; if (W.t === SEE[0] * 600) W.ev.push(['seeh']);
  const n = new Array(W.P.length).fill(0); for (const b of W.B) if (b.t === 'harbor' && b.done && !b.dead && b.p >= 0 && W.P[b.p].alive && n[b.p] < SEE[3]) { const p = W.P[b.p]; n[b.p]++; p.res[2] += SEE[1]; p.sum.got[2] += SEE[1]; p.res[1] += SEE[2]; p.sum.got[1] += SEE[2]; }
}
// Handelsposten auf Inseln standen manchmal in einem geschlossenen Ring aus Wald: Wer landete, kam nicht hin, und der Sieg über alle Posten war für niemanden möglich. Beim Anlegen der Karte wird von jedem Posten
// zu jedem Uferstück seiner Umgebung, das sonst abgeschnitten wäre, der kürzeste Weg durch den Wald frei gemacht, zwei Zellen breit. cfg.pfad: fehlt bei alten Spielständen, dann bleibt ihre Karte, wie sie war
export function pfade(M) {
  const { N, ter, res, amt } = M, land = c => ter[c] === 0 || ter[c] === 2, frei = c => land(c) && (!res[c] || res[c] === 5), wald = c => land(c) && res[c] === 1, D4 = [1, -1, N, -N], R = 26;
  for (const [mx, my] of M.marks) for (let n = 0; n < 8; n++) {
    const nah = c => Math.abs(c % N - mx) < R && Math.abs(((c / N) | 0) - my) < R, d = new Int32Array(N * N).fill(-1), von = new Int32Array(N * N), at = []; let Q = []; for (let j = -1; j < 3; j++) for (let i = -1; i < 3; i++) { const c = (my + j) * N + mx + i; if (frei(c) && d[c] < 0) { d[c] = 0; von[c] = -1; Q.push(c); } }
    // Ringe gleicher Waldtiefe: erst alles Freie fluten, dann einen Baum tiefer
    for (let k = 0; Q.length; k++) { const next = []; for (let h = 0; h < Q.length; h++) { const c = Q[h]; for (const e of D4) { const q = c + e; if (q < 0 || q >= N * N || d[q] >= 0 || !nah(q)) continue; if (frei(q)) { d[q] = k; von[q] = c; Q.push(q); } else if (wald(q)) { d[q] = k + 1; von[q] = c; next.push(q); } } if (k && frei(c) && D4.some(e => ter[c + e] === 1)) at.push(c); } if (at.length) break; Q = next; }
    if (!at.length) break; for (let c = at[0]; c >= 0; c = von[c]) for (const q of [c, c + 1, c + N, c + N + 1]) if (wald(q)) { res[q] = 0; amt[q] = 0; }
  }
}
