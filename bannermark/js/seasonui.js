// Jahreszeiten auf dem Schirm: Schild mit Restzeit, Ankündigung, Meldungen und Klänge. Die Regeln stehen in season.js, das Bild in seasonview.js.
import { HZ } from './sim.js'; import { tx } from './lang.js'; import { svg } from './icons.js'; import { play } from './audio.js'; import { SEASON, YEAR, WINTER, next, left } from './season.js';
const mmss = s => `${Math.floor(Math.max(0, s) / 60)}:${String(Math.floor(Math.max(0, s) % 60)).padStart(2, '0')}`, wet = W => W.fzL.length > 0;
export const NAME = { spring: ['Frühling', 'Spring'], summer: ['Sommer', 'Summer'], autumn: ['Herbst', 'Autumn'], winter: ['Winter', 'Winter'], dry: ['Trockenzeit', 'Dry season'], rainy: ['Regenzeit', 'Rainy season'] };
const pct = s => { const d = Math.round((SEASON[s].crop - 1) * 100); return d ? [`Felder und Beeren ${d > 0 ? '+' : '−'}${Math.abs(d)} %.`, `Fields and berries ${d > 0 ? '+' : '−'}${Math.abs(d)}%.`] : ['Felder und Beeren bringen den normalen Ertrag.', 'Fields and berries yield the normal amount.']; };
const MORE = { spring: ['Weidetiere vermehren sich schneller, Fischer fangen in Flüssen und Seen mehr.', 'Pasture animals breed faster, and fishers catch more in rivers and lakes.'], winter: ['Flüsse und Seen frieren zu und tragen Truppen. Auf Eis wird nicht gebaut, Schiffe liegen fest.', 'Rivers and lakes freeze over and carry troops. There is no building on ice, and ships are stuck.'] };
// Schild oben: laufende Jahreszeit und Rest. Kurz vor dem Wechsel und bei Rissen im Eis warnt es
export function seasonChip(W) {
  const J = W.jz; if (!J) return ''; const k = SEASON[J.s].k, s = Math.max(0, (J.t1 - W.t) / HZ), n = next(W.cfg.look, J.s), m = pct(J.s), x = k === 'winter' && !wet(W) ? null : MORE[k], tip = `${tx(NAME[k])}. ${tx(m)}${x ? ' ' + tx(x) : ''} ${tx(['Danach', 'Next'])}: ${tx(NAME[SEASON[n].k])}`;
  return `<button class="chip sea${J.st === 2 || (s <= YEAR.warn && n === WINTER) ? ' warn' : ''}" data-t="${tip}">${svg(J.st === 2 ? 'thaw' : k)}<span>${tx(NAME[k])}</span><b>${mmss(s)}</b></button>`;
}
export function seasonNews(ui) {
  const { W } = ui; if (ui.a.me < 0) return; for (const e of W.ev) if (e[0] === 'season') {
    const [, ph, s, sec] = e, k = SEASON[s].k, w = wet(W); if (ph === 0 && !(W.jz.st && w)) { ui.alert(tx(k === 'winter' ? [`In ${sec} s kommt der Winter: Felder bringen halb so viel${w ? ', Flüsse und Seen frieren zu' : ''}. Vorräte anlegen!`, `Winter comes in ${sec} s: fields yield half as much${w ? ' and rivers and lakes freeze over' : ''}. Stock up!`] : [`${NAME[k][0]} in ${sec} s`, `${NAME[k][1]} in ${sec} s`]), { i: k, c: k === 'winter' ? 'bad' : '', ms: 9000 }); play('mark', .35); }
    if (ph === 1) { const m = pct(s); ui.alert(`${tx(NAME[k])}: ${tx(m)}`, { i: k, c: SEASON[s].crop > 1.1 ? 'gold' : '', ms: 9000 }); play(k === 'winter' ? 'wolf' : k === 'rainy' ? 'thunder' : 'free', k === 'rainy' ? .3 : .4); }
    if (ph === 2) { ui.alert(tx(['Das Eis trägt: Flüsse und Seen sind begehbar, auch für den Feind', 'The ice holds: rivers and lakes can be crossed, by the enemy too']), { i: 'thaw', c: 'gold', ms: 10000 }); play('mark', .5); }
    if (ph === 3) { ui.alert(tx([`Tauwetter: Das Eis bekommt Risse und bricht in ${sec} s. Niemand betritt es mehr, Truppen gehen von selbst ans Ufer`, `Thaw: the ice is cracking and breaks up in ${sec} s. Nobody steps onto it any more, troops walk ashore by themselves`]), { i: 'thaw', c: 'bad', ms: 12000 }); play('alarm', .35); }
    if (ph === 4) ui.alert(tx(['Das Eis ist aufgebrochen, Schiffe fahren wieder', 'The ice has broken up, ships can sail again']), { i: 'thaw', ms: 6000 });
  }
}
