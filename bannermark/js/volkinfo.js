// Völkerauswahl, nur Daten (ohne DOM): Gruppen nach Herkunft, Spielstile aus den Werten des Volkes, Stärken und Schwächen aus seinen Sätzen, Suche.
// Nichts davon steht doppelt: Was ein Volk kann, kommt aus FACTIONS (data.js) und lacking (nation.js); hier wird es nur geordnet
import { FACTIONS, UNITS, isTest } from './data.js'; import { lacking, unitName } from './nation.js'; import { lang, tx } from './lang.js';
// Die eine Stelle für die Einteilung nach Herkunft (Nummern aus FACTIONS). Jedes wählbare Volk steht in genau einer Gruppe, das prüft tools/ui.mjs
const ANT = [8, 9, 34, 38], MIT = [26, 14, 58, 62, 25, 27, 33, 56], NEU = [29, 28, 31, 61, 22, 32, 41, 30, 60, 40, 42];
export const GROUPS = [
  { k: 'eu', n: ['Europäer', 'Europeans'], sub: [{ n: ['Antike', 'Antiquity'], L: ANT }, { n: ['Mittelalter', 'Middle Ages'], L: MIT }, { n: ['Neuzeit', 'Modern era'], L: NEU }], L: [...ANT, ...MIT, ...NEU] },
  { k: 'or', n: ['Orient und Nordafrika', 'Middle East and North Africa'], L: [12, 36, 64, 23, 35, 63, 57, 18, 11, 43] }, { k: 'as', n: ['Asiaten', 'Asians'], L: [10, 21, 24, 44, 54, 66, 37, 15, 39] }, { k: 'af', n: ['Afrikaner', 'Africans'], L: [13, 19, 55, 65] }, { k: 'am', n: ['Amerikaner', 'Americans'], L: [16, 17] }, { k: 'sue', n: ['Südsee', 'Pacific'], L: [59, 67] },
  { k: 'sag', n: ['Sagenvölker', 'Peoples of legend'], L: [0, 1, 2, 3, 4, 5, 6, 7, 45, 46, 47, 48, 49, 50, 51, 52, 53] }];
// Das Test-Volk zählt zu den Europäern, erscheint aber nur, wenn die Auswahl es freigibt (menu.js allowF). Ein neues Volk ohne Eintrag landet unter „Weitere“, statt zu fehlen
const rest = FACTIONS.map((_, i) => i).filter(i => !GROUPS.some(g => g.L.includes(i))); if (rest.length) { const T = rest.filter(isTest), W = rest.filter(i => !isTest(i)); GROUPS[0].L.push(...T); GROUPS[0].sub[2].L.push(...T); if (W.length) GROUPS.push({ k: 'rest', n: ['Weitere', 'More'], L: W }); }
const lt = v => typeof v === 'number' && v < 1, gt = v => typeof v === 'number' && v > 1;
// Spielstil: [Schlüssel, Symbol, Regel(mod, Art der Haupttruppe)]
const ST = [
  ['luft', 'wind', (m, T) => T('air')], ['fuss', 'army', (m, T) => T('inf') && T('melee')], ['schutz', 'shot', (m, T) => T('range') && !T('siege')], ['reiter', 'stable', (m, T) => T('cav') || lt(m.cavCost) || gt(m.cavSpd) || lt(m.stableTime)],
  ['see', 'anchor', (m, T) => T('ship') || lt(m.shipCost) || lt(m.warCost)], ['belag', 'build', (m, T) => T('siege') || lt(m.siegeCost) || !!m.engine], ['wehr', 'walls', m => gt(m.wallHp) || gt(m.fortSpd) || lt(m.fortSpd)],
  ['raub', 'fire', m => !!m.raid || !!m.loot], ['handel', 'trade', m => gt(m.trade) || gt(m.trade?.gold)], ['acker', 'farm', m => gt(m.farm) || lt(m.farmCost)], ['wissen', 'research', m => lt(m.techCost) || lt(m.techTime) || lt(m.stepCost) || lt(m.smith)]];
export const STYLES = ST.map(([k, ic]) => [k, ic]);
export const stylesOf = f => { const F = FACTIONS[f], T = new Set(UNITS[F.unit]?.tags), m = F.mod || {}; return ST.filter(s => s[2](m, k => T.has(k))).map(s => s[0]); };
// Sätze, die ganz ein Nachteil sind (Volk: Nummer des Satzes) …
const WEAK = { 27: 2, 28: 2, 29: 2, 31: 2, 32: 2, 37: 2, 38: 2, 39: 2, 40: 2, 41: 2, 42: 2, 43: 2, 44: 2, 45: 2, 46: 2, 47: 2, 48: 2, 49: 2, 50: 2, 52: 2, 53: 2, 54: 2, 55: 2, 56: 2, 57: 2, 58: 2, 59: 2, 60: 2, 61: 2, 62: 2, 63: 2, 64: 2, 65: 2, 66: 2, 67: 2 };
// … und solche, die beides sagen: [Satz, ab hier Nachteil (de, en), wer gemeint ist (de, en)]
const SPLIT = { 10: [0, ', kosten aber', ' but costs', 'Nahkämpfer zu Fuß kosten', 'Foot melee costs'], 23: [0, ', haben aber', ' but has', 'Fußtruppen haben', 'Infantry has'], 24: [2, ', Nahkämpfer zu Fuß dafür', ', but foot melee takes', 'Nahkämpfer zu Fuß halten', 'Foot melee endures', ' aus'], 25: [2, ', Reiter', ', cavalry', 'Reiter', 'Cavalry'], 26: [0, ', kosten aber', ' but cost', 'Fußtruppen und Reiter kosten', 'Infantry and cavalry cost'], 33: [0, ', kosten aber', ' but cost', 'Nahkämpfer zu Fuß und Reiter kosten', 'Foot melee and cavalry cost'], 34: [2, ', Mauern', ', walls', 'Mauern', 'Walls'], 36: [2, ', Nahkämpfer', ', foot', 'Nahkämpfer', 'Foot'] };
// { gut, schlecht }: fertige Sätze in der eingestellten Sprache, fehlt: Truppen, die es bei diesem Volk nicht gibt
export function sides(f) {
  const gut = [], schlecht = [], en = lang === 'en' ? 1 : 0, S = SPLIT[f]; FACTIONS[f].plus.forEach((p, i) => { const s = tx(p), at = S?.[0] === i ? s.indexOf(S[1 + en]) : -1; if (at > 0) { gut.push(s.slice(0, at)); schlecht.push(S[3 + en] + s.slice(at + S[1 + en].length) + (en ? '' : S[5] || '')); } else (WEAK[f] === i ? schlecht : gut).push(s); });
  return { gut, schlecht, fehlt: f === 59 || f === 67 ? [] /* steht schon im Satz „Keine Pferde“ */ : lacking(f).filter(k => UNITS[k]).map(k => tx(unitName(k, f) || UNITS[k].n)) };
}
// Suche: Name in beiden Sprachen, Beschreibung, Haupttruppe und Sonderbau; ohne Rücksicht auf Akzente und Umlautschreibung
const flat = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/ß/g, 'ss'), loose = s => flat(s).replace(/([aou])e/g, '$1'), hay = FACTIONS.map(F => loose([...[F.n].flat(), ...[F.uniq.n].flat(), ...[UNITS[F.unit]?.n].flat()].join(' ')));
export const finds = (f, q) => { const w = loose(q.trim()).split(/\s+/).filter(Boolean); return w.every(x => hay[f].includes(x)); };
export const open = f => !isTest(f);
