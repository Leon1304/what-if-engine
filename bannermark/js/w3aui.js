// Knöpfe, Zielwahl, Texte, Meldungen und Klänge der Völker 54–60 (Regeln in w3a.js, Bild in w3aview.js)
import { FACTIONS, UNITS } from './data.js'; import { L, t } from './lang.js'; import { play } from './audio.js'; import { svg } from './icons.js'; import { FYRD, staff } from './w3a.js';
const coarse = () => matchMedia('(pointer:coarse)').matches;
Object.assign(L, {
  w3aWait: ['Das braucht noch einen Moment', 'That needs another moment'],
  w3aArm: ['Zu den Speeren', 'To arms'], w3aArmD: ['Die ausgewählten Siedler greifen zu Speer und Schild und werden Fyrdmänner, für {0} Holz je Mann. Solange sie kämpfen, erntet niemand', 'The selected settlers take up spear and shield and become fyrdmen, for {0} wood each. While they fight, nobody brings in the harvest'],
  w3aFarm: ['Zurück aufs Feld', 'Back to the fields'], w3aFarmD: ['Die ausgewählten Fyrdmänner legen die Speere ab und sind wieder Siedler. Das kostet nichts', 'The selected fyrdmen lay down their spears and are settlers again. This costs nothing'],
  w3aArmed: ['Der Fyrd steht unter Waffen: {0}', 'The fyrd is under arms: {0}'], w3aHome: ['Zurück an der Arbeit: {0}', 'Back at work: {0}'],
  w3aMap: ['Karte zeichnen', 'Draw a map'], w3aMapD: ['Deckt eine Gegend mit 16 m Umkreis auf, auch weit weg, und zeigt zwölf Sekunden lang, was dort steht. Der Ort lässt sich auch auf der kleinen Karte wählen', 'Reveals an area of 16 m around any spot, however far, and shows for twelve seconds what stands there. You can also pick the spot on the small map'],
  w3aMapH: ['Karte: Ort anklicken, auch auf der kleinen Karte. Rechtsklick bricht ab', 'Map: click a spot, on the small map too. Right-click cancels'], w3aMapT: ['Karte: Ort antippen, auch auf der kleinen Karte', 'Map: tap a spot, on the small map too'],
  w3aHaka: ['Atem holen: {0} s', 'Catching his breath: {0} s'], w3aHakaOk: ['Bereit für den Haka', 'Ready for the haka'], w3aDuo: ['Einer ist ausgefallen, sie laden langsamer', 'One is out of action, they reload more slowly'],
  w3aStud: ['Weiden in der Nähe: {0}. Reiter kosten {1} % weniger', 'Pastures nearby: {0}. Cavalry costs {1}% less'], w3aPakt: ['Geltende Verträge: {0}', 'Treaties in force: {0}'], w3aBurh: ['Siedler auf dem Wall: {0}. {1} Pfeile mehr', 'Settlers on the rampart: {0}. {1} more arrows'], w3aBaray: ['Bewässerte Felder: {0}', 'Watered fields: {0}'], w3aFeit: ['Faktoren und Schreiber: {0} Plätze belegt', 'Factors and clerks: {0} places taken'],
  w3aLoot: ['Beute: {0} Nahrung, {1} Gold', 'Spoils: {0} food, {1} gold'], w3aRob: ['Husaren jagen deine Siedler! Speere helfen', 'Hussars are hunting your settlers! Spears help'],
});
const spot = (o, W) => W.find(i => !o[i]), FREE = [2, 3, 4, 8, 12, 1, 9, 13, 14], cool = (W, S, k, cd) => { const n = Math.min(...S.map(u => Math.max(0, (u[k] || 0) - W.t))); return n > 0 ? `<i class="cool" style="--p:${Math.min(100, Math.round(n / cd * 100))}%"></i><u>${Math.ceil(n / 10)}</u>` : ''; };
export function w3aCards(H, o) {
  const { a, W, p } = H; if (!W.w3a || a.me < 0 || !p?.alive || W.over || H.page) return o; const S = a.units(); if (!S.length) return o; const ids = L => L.map(u => u.id);
  if (FACTIONS[p.f].uniq.burh) { const Q = S.filter(u => u.t === 'worker'); if (Q.length) { const i = spot(o, [...FREE, 10, 11, 7, 6, 5]), k = cool(W, Q, 'lvy', FYRD.rest), w = UNITS.sp58a.art.fyrd; if (i != null) o[i] = { html: svg('fyrd') + k, n: t('w3aArm'), d: t('w3aArmD', w), cost: [0, w * Q.length, 0, 0], badge: Q.length > 1 ? Q.length : '', why: p.age < FYRD.age ? 'age' : k ? 'w3aWait' : W.can(p, [0, w, 0, 0]) ? '' : 'poor', on: () => a.cmd({ c: 'w3a', k: 'speere', u: ids(Q) }) }; } }
  const R = S.filter(u => UNITS[u.t].art?.fyrd); if (R.length) { const i = spot(o, FREE), k = cool(W, R, 'lvy', FYRD.rest); if (i != null) o[i] = { html: svg('farm') + k, n: t('w3aFarm'), d: t('w3aFarmD'), badge: R.length > 1 ? R.length : '', why: k ? 'w3aWait' : '', on: () => a.cmd({ c: 'w3a', k: 'feld', u: ids(R) }) }; }
  const K = S.filter(u => UNITS[u.t].art?.karte); if (K.length) { const i = spot(o, FREE), k = cool(W, K, 'kar', UNITS[K[0].t].art.karte[2]); if (i != null) o[i] = { html: svg('karte') + k, n: t('w3aMap'), d: t('w3aMapD'), why: k ? 'w3aWait' : '', act: a.inp.mode?.c === 'w_karte', on: () => { if (a.inp.mode?.c === 'w_karte') { a.inp.cancel(); return; } a.inp.aimFor('w_karte'); H.hint(t(coarse() ? 'w3aMapT' : 'w3aMapH')); } }; } return o;
}
// Zeile im Feld der Einheit und des eigenen Gebäudes
export function w3aInfo(H, u) { const W = H.W, q = UNITS[u.t].art; if (!W.w3a || !q || u.p !== H.a.me) return ''; if (q.haka) { const n = Math.ceil(((u.hak || 0) - W.t) / 10); return n > 0 ? `<p class="dim">${t('w3aHaka', n)}</p>` : `<p class="good">${t('w3aHakaOk')}</p>`; } return q.duo && u.hp < W.P[u.p].st[u.t].hp * .5 ? `<p class="bad">${t('w3aDuo')}</p>` : ''; }
export function w3aBld(H, b) {
  const W = H.W; if (!W.w3a || b.t !== 'uniq' || !b.done || b.p !== H.a.me) return ''; const p = W.P[b.p], q = FACTIONS[p.f].uniq, say = (k, ...v) => `<p class="${v[0] ? 'good' : 'dim'}">${t(k, ...v)}</p>`;
  if (q.stud) return say('w3aStud', p.stu || 0, Math.round((p.stu || 0) * q.stud[1] * 100)); if (q.tafel) return W.dip ? say('w3aPakt', b.taf || 0) : ''; if (q.burh) return say('w3aBurh', b.bsi || 0, Math.floor((b.bsi || 0) / q.burh[0])); if (q.baray) return say('w3aBaray', W.B.filter(f => f.ba && f.p === b.p).length); if (q.feit) return `<p class="dim">${t('w3aFeit', staff(W, p))}</p>`; return '';
}
// Karte an dieser Stelle zeichnen (Spielfeld oder kleine Karte)
export function chart(a, x, y) { const S = a.units().filter(u => UNITS[u.t].art?.karte); if (S.length) { a.cmd({ c: 'w3a', k: 'karte', u: S.map(u => u.id), x, y }); play('order'); } a.inp.cancel(); return !!S.length; }
export function w3aTarget(I, c, x, y) { if (c !== 'w_karte') return false; const g = I.a.view.ground(x, y); if (chart(I.a, g[0], g[1])) I.flag(g, 0xffe2a0); return true; }
// Meldungen und Klänge, alles aus dem vorhandenen Bestand. Gleiches höchstens alle paar Sekunden
export function w3aNews(H) {
  const { W, a } = H, me = a.me, E = a.ears; if (!W.w3a) return; const N = H.w3n?.W === W ? H.w3n : (H.w3n = { W }), once = (k, n) => { if (W.t >= (N[k] ?? -1) || N[k] - W.t > 9e3) { N[k] = W.t + n; return true; } return false; }, id = i => W.id.get(i); let up = 0, down = 0;
  for (const e of W.ev) switch (e[0]) {
    case 'haka': { const u = id(e[1]); if (u) { E.at('drums', u.x, u.y, .8); E.at('march', u.x, u.y, .7); E.cry('cheer', u.x, u.y, { v: .9 }); } break; }
    case 'ramm': if (once('ramm', 3)) { E.at('ram', e[2], e[3], .6); E.at('gallop', e[2], e[3], .5); } break;
    case 'raub': if (e[1] === me) { N.f = (N.f || 0) + e[4]; N.g = (N.g || 0) + e[5]; if (once('coin', 5)) E.at('coin', e[2], e[3], .6); if (once('loot', 60)) { H.toast(t('w3aLoot', N.f, N.g)); N.f = N.g = 0; } } break;
    case 'fyrd': if (e[2] === me) { if (e[3]) up++; else down++; } else { const u = id(e[1]); if (u && once('fy', 10)) E.at('spear', u.x, u.y, .5); } break;
    case 'karte': if (e[1] === me) { play('done'); H.dirty(); } break;
    case 'die': if (e[3] === me && e[2] === 'worker' && me >= 0 && W.P.some(p => p.f === 56 && p.alive && W.foe(me, p.i)) && once('rob', 600)) { for (const u of W.U) if (u.t === 'f56' && !u.dead && W.foe(me, u.p) && Math.abs(u.x - e[4]) + Math.abs(u.y - e[5]) < 8) { H.alert(t('w3aRob'), { i: 'people', c: 'bad', x: e[4], y: e[5] }); play('warn'); break; } } break;
  }
  if (up) { H.toast(t('w3aArmed', up)); play('war'); H.dirty(); } if (down) { H.toast(t('w3aHome', down)); play('place'); H.dirty(); }
}
