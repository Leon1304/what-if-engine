// Sprüche der Computergegner im Spiel: Meldung links mit Name und Volksfarbe, dazu die Stimme aus assets/taunts.mp3 bzw. taunts_de.mp3 (Sprache wie die Rufe).
// Gezeigt wird nur, was den Spieler betrifft oder groß ist: Angriff auf ihn (erster, großer), Halle eines Gegners fällt, Gegner zieht im Zeitalter an ihm vorbei, Aufgabe, Sieg.
// Je Computer höchstens ein Spruch alle 90 s Spielzeit; Aufgabe und Sieg kommen nur einmal und immer. Reines Bild und Ton: die Ereignisse kommen aus ai.js ('taunt') und sim.js ('age', 'over')
// Welcher Satz: sayPicks (persona.js) aus Kartennummer, Takt, Spieler und Anlass, für jeden Anlass jeder KI, auch wenn er hier nicht gezeigt wird. So sagt die KI im Netzspiel auf allen Rechnern dasselbe
import { COLORS } from './data.js'; import { SAYS, TRAITS, sayPicks } from './persona.js'; import { tx, lang } from './lang.js'; import { voiceBus } from './audio.js'; import { TAUNTS, TAUNTS_DE } from './taunts.js';
const GAP = 900, MARK = .1, last = new WeakMap(), mem = new WeakMap(); let B = null, P = null, said = null;
export const tauntState = () => ({ file: B?.l || null, said });
export function talk(hud) {
  const W = hud.W, me = hud.a.me; if (me < 0 || !W?.P[me]) return; if (!B && !P) { const V = voiceBus(); if (V && W.P.some(q => q.ai >= 0)) load(V); }
  let m = mem.get(W); if (!m) mem.set(W, (m = {}));
  for (const [p, what, i, e] of sayPicks(W, m)) { const k = e[0];
    if (k === 'taunt' ? what === 'quit' || (what === 'hall' && W.foe(me, p)) || ((what === 'first' || what === 'big') && e[3] === me) : k === 'age' ? p !== me && W.foe(me, p) && e[2] > W.P[me].age : p !== me) speak(hud, W, p, what, i); }
}
function speak(hud, W, p, what, i) {
  const Q = W.P[p], T = last.get(W) || {}; last.set(W, T); if (what !== 'quit' && what !== 'win' && W.t - (T[p] ?? -1e9) < GAP) return; T[p] = W.t;
  const tr = TRAITS[Q.trait] ? Q.trait : 0, L = SAYS[tr][what], [a, b] = lang === 'de' ? ['„', '“'] : ['“', '”'];
  hud.alert(`${Q.name}: ${a}${tx(L[i])}${b}`, { i: 'chat', col: COLORS[Q.color], c: 'say', ms: 11000 }); said = `${TRAITS[tr].k}_${what}_${i}`; voice(said);
}
// Stimme: eigene Datei je Sprache, einmal geladen. Ist sie beim ersten Spruch noch nicht da, spricht er nur, wenn sie binnen 2,5 s ankommt
function load(V) {
  if (P?.l === V.l) return P.p; const o = { l: V.l }; P = o; let D = V.A; try { D = new OfflineAudioContext(1, 1, 32000); } catch { /* dann in voller Rate */ }
  o.p = fetch(new URL('../assets/' + (V.l === 'de' ? 'taunts_de.mp3' : 'taunts.mp3'), import.meta.url), { priority: 'low' }).then(r => { if (!r.ok) throw Error(r.status); return r.arrayBuffer(); }).then(d => D.decodeAudioData(d)).then(b => { const x = b.getChannelData(0), m = b.sampleRate * .4; let i = 0; while (i < m && Math.abs(x[i]) < .3) i++; B = { b, o: i < m ? i / b.sampleRate - MARK : 0, l: V.l }; return B; }).catch(() => { if (P === o) P = null; return null; });
  return o.p;
}
function voice(key) {
  const V = voiceBus(); if (!V) return; const c = (V.l === 'de' ? TAUNTS_DE : TAUNTS)[key]; if (!c) return; if (B?.l === V.l) return play(V, B, c); const t = performance.now(); load(V).then(b => { if (b?.l === V.l && performance.now() - t < 2500) play(V, b, c); });
}
function play(V, b, [t, d]) {
  const A = V.A, n = A.currentTime, s = A.createBufferSource(), g = A.createGain(); s.buffer = b.b; g.gain.value = .95; s.connect(g); g.connect(V.bus); s.start(n, Math.max(0, t + b.o), d); s.onended = () => g.disconnect();
  const k = V.duck.gain; k.cancelScheduledValues(n); k.setTargetAtTime(.55, n, .05); k.setTargetAtTime(1, n + d, .3);
}
