// Medaillen nach der Partie: reine Auswertung der Zähler in p.sum (sim.js zählt nur mit, ändert nichts am Ablauf). Ohne DOM, auch in tools/features.mjs nutzbar.
// Es gibt nur Medaillen, für die Daten da sind: Ältere Spielstände ohne einen Zähler (built, fell, trade, loot) bekommen diese Medaille nicht.
// Meiste (hi): Bester Feldherr (besiegte Feinde), Baumeister (fertige Gebäude ohne Mauerstücke und Fallen), Händler (Gold aus Handel), Sammler (alle Rohstoffe), Entdecker (Kisten und Schätze); Wert über 0.
// Schnellster Aufstieg: wer das höchste erreichte Zeitalter zuerst erreicht hat (nur wenn jemand über das Startzeitalter kam).
// Wenigste (lo): Ohne Verluste (verlorene Einheiten, unter allen, die gekämpft haben) und Eiserne Mauer (an Feinde verlorene Gebäude, unter den Überlebenden mit eigenen Bauten).
// Gibt es für eine „Wenigste“-Medaille nur einen Anwärter, bekommt er sie nur ohne einen einzigen Verlust. Gleichstand: alle Gleichen bekommen sie.
const num = v => (typeof v === 'number' && Number.isFinite(v) ? v : null), sum = a => (Array.isArray(a) ? Math.round(a.reduce((s, v) => s + (+v || 0), 0)) : null);
export const MEDALS = [
  { k: 'general', v: p => num(p.sum?.kill), hi: 1 },
  { k: 'rise' },
  { k: 'builder', v: p => num(p.sum?.built), hi: 1 },
  { k: 'trader', v: p => num(p.sum?.trade), hi: 1 },
  { k: 'hoard', v: p => sum(p.sum?.got), hi: 1 },
  { k: 'finder', v: p => num(p.sum?.loot), hi: 1 },
  { k: 'safe', v: p => num(p.sum?.lost), in: p => (num(p.sum?.kill) || 0) >= 5 },
  { k: 'iron', v: p => num(p.sum?.fell), in: p => p.alive && (num(p.sum?.built) || 0) >= 3, need: P => P.some(p => (num(p.sum?.razed) || 0) > 0) },
];
// → { won: [{ k, who: [Spielernummer …], v, age }], by: [[{ k, v, age }, …] je Spieler] }
export function medals(W) {
  const P = W.P, won = [], by = P.map(() => []), give = (k, L, v, age) => { if (!L.length) return; won.push({ k, who: L.map(p => p.i ?? P.indexOf(p)), v, age }); for (const p of L) by[p.i ?? P.indexOf(p)].push({ k, v, age }); };
  for (const m of MEDALS) {
    if (m.k === 'rise') { const top = Math.max(...P.map(p => p.age | 0)); if (top <= (W.cfg?.age | 0)) continue; const L = P.filter(p => (p.age | 0) === top && num(p.sum?.ages?.[top]) != null); if (!L.length) continue; const t = Math.min(...L.map(p => p.sum.ages[top])); give('rise', L.filter(p => p.sum.ages[top] === t), t, top); continue; }
    if (P.some(p => m.v(p) == null) || (m.need && !m.need(P))) continue; const L = P.filter(p => !m.in || m.in(p)); if (!L.length) continue;
    const V = L.map(m.v), b = m.hi ? Math.max(...V) : Math.min(...V); if (m.hi ? b <= 0 : L.length < 2 && b > 0) continue; give(m.k, L.filter((p, i) => V[i] === b), b);
  }
  return { won, by };
}
