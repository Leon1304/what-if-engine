// Knöpfe, Zielwahl, Texte, Meldungen und Klänge der Völker 45–49 (Regeln in w2a.js, Bild in w2aview.js)
import { FACTIONS, UNITS } from './data.js'; import { ratBait, riseCost, RATTEN } from './w2a.js'; import { unitName } from './nation.js'; import { L, t, tx } from './lang.js'; import { play } from './audio.js'; import { svg } from './icons.js';
const coarse = () => matchMedia('(pointer:coarse)').matches;
Object.assign(L, {
  w2aWait: ['Das braucht noch einen Moment', 'That needs another moment'], w2aBait: ['Ratten gehen nur in feindliche Felder, Weiden und Brunnen', 'Rats only go into enemy fields, pastures and wells'],
  w2aRat: ['Ratten schicken', 'Send rats'], w2aRatD: ['Lockt Ratten in ein feindliches Feld, eine Weide oder einen Brunnen: Eine Minute lang kommt nur die Hälfte heraus, Brunnen bewässern nichts. Ein Heiler im Umkreis von {0} m vertreibt sie schnell', 'Lures rats into an enemy field, pasture or well: for one minute it yields only half, wells water nothing. A healer within {0} m drives them out quickly'],
  w2aRatH: ['Ratten: feindliches Feld oder Brunnen anklicken, Rechtsklick bricht ab', 'Rats: click an enemy field or well, right-click cancels'], w2aRatT: ['Ratten: feindliches Feld oder Brunnen antippen, nochmal auf den Knopf beendet', 'Rats: tap an enemy field or well, tap the button again to finish'],
  w2aSmoke: ['Rauch', 'Smoke'], w2aSmokeD: ['Dichter Rauch um den Magier, acht Sekunden lang: Eigene und verbündete Truppen darin sieht man erst aus der Nähe, Pfeile treffen kaum. Flächentreffer von Geschützen wirken voll', 'Thick smoke around the mage for eight seconds: own and allied troops inside are seen only from close by, arrows hardly hit. Area hits of siege engines work in full'],
  w2aHill: ['Hügel ruhen lassen', 'Let the mound rest'], w2aHillOn: ['Hügel wecken', 'Wake the mound'], w2aHillD: ['{0} von {1} warten im Hügel. Alle sechs Sekunden steht einer auf und kostet 40 % des Üblichen. Fällt der Hügel, sind sie verloren', '{0} of {1} wait inside the mound. Every six seconds one rises for 40 % of the usual cost. If the mound falls, they are lost'], w2aNext: [' Als Nächster: {0}', ' Next: {0}'], w2aEmpty: ['Noch wartet niemand. Gefallene Fußsoldaten und Reiter kommen von selbst hierher', 'Nobody is waiting yet. Fallen foot soldiers and riders come here by themselves'],
  w2aRatMe: ['Ratten in deinen Feldern! Ein Heiler daneben vertreibt sie', 'Rats in your fields! A healer next to them drives them out'], w2aRatOk: ['Die Ratten sind im Feld', 'The rats are in'], w2aRatEnd: ['Die Ratten sind fort', 'The rats are gone'],
  w2aThief: ['Diebe in deinem Lager! Stell Wachen daneben', 'Thieves in your stores! Post guards next to them'], w2aLoot: ['Beute: {0} {1}', 'Loot: {0} {1}'], w2aGuard: ['Hier steht eine Wache, so gibt es nichts zu holen', 'There is a guard here, nothing to be had'],
  w2aFound: ['Eine verborgene Zitadelle ist entdeckt', 'A hidden citadel has been found'], w2aRise: ['Gefallene stehen am Grabhügel wieder auf', 'The fallen rise again at the burial mound'], w2aFull: ['Am Grabhügel fehlen Rohstoffe oder Wohnraum', 'The burial mound lacks resources or housing'], w2aNight: ['Die Nacht gehört dem Schattenorden: Fußvolk ist nun kaum zu sehen', 'The night belongs to the Shadow Order: foot troops are now hard to see'], w2aNightFoe: ['Es wird Nacht. Der Schattenorden ist nun kaum zu sehen: Türme und Kundschafter decken auf', 'Night falls. The Shadow Order is now hard to see: towers and scouts reveal it'],
});
const spot = (o, W) => W.find(i => !o[i]), FREE = [2, 3, 4, 8, 12, 1, 9, 13, 14], cool = (W, S, cd) => { const n = Math.min(...S.map(u => Math.max(0, (u.pau || 0) - W.t))); return n > 0 ? `<i class="cool" style="--p:${Math.min(100, Math.round(n / cd * 100))}%"></i><u>${Math.ceil(n / 10)}</u>` : ''; };
export function w2aCards(H, o) {
  const { a, W, p } = H; if (!W.w2a || a.me < 0 || !p?.alive || W.over || H.page) return o; const S = a.units();
  if (S.length) {
    const R = S.filter(u => UNITS[u.t].art?.rats), Q = S.filter(u => UNITS[u.t].art?.smoke);
    if (R.length) { const i = spot(o, FREE), k = cool(W, R, UNITS[R[0].t].art.rats[1]); if (i != null) o[i] = { html: svg('ratten') + k, n: t('w2aRat'), d: t('w2aRatD', RATTEN.heal), why: k ? 'w2aWait' : '', act: a.inp.mode?.c === 'w_ratten', on: () => { if (a.inp.mode?.c === 'w_ratten') { a.inp.cancel(); return; } a.inp.aimFor('w_ratten'); H.hint(t(coarse() ? 'w2aRatT' : 'w2aRatH')); } }; }
    if (Q.length) { const i = spot(o, FREE), k = cool(W, Q, UNITS[Q[0].t].art.smoke[2]); if (i != null) o[i] = { html: svg('rauch') + k, n: t('w2aSmoke'), d: t('w2aSmokeD'), why: k ? 'w2aWait' : '', on: () => a.cmd({ c: 'w2a', k: 'rauch', u: Q.map(u => u.id) }) }; } return o;
  }
  const b = a.blds()[0], q = FACTIONS[p.f].uniq; if (!b || b.p !== a.me || b.t !== 'uniq' || !b.done || !q.tomb) return o;
  const n = b.grab?.length || 0, i = spot(o, [10, 11, 12, 8, 9]); if (i != null) o[i] = { icon: 'grabhuegel', n: t(b.grZ ? 'w2aHillOn' : 'w2aHill'), d: n ? t('w2aHillD', n, q.tomb[0]) + t('w2aNext', tx(unitName(b.grab[0], p.f))) : t('w2aEmpty'), badge: n || '', cost: n ? riseCost(W, p, b.grab[0]) : undefined, act: !!b.grZ, on: () => a.cmd({ c: 'w2a', k: 'ruhe', b: b.id }) }; return o;
}
// Zielklick aus input.js: true = es ging um Ratten
export function w2aTarget(I, c, x, y, q) {
  if (c !== 'w_ratten') return false; const a = I.a, W = a.s.W, S = a.units().filter(u => UNITS[u.t].art?.rats), e = a.view.pick(x, y, 1.4); if (!S.length) { I.cancel(); return true; }
  if (!e || !ratBait(e) || !W.foe(a.me, e.p)) { a.hud.why('w2aBait'); play('no'); return true; } a.cmd({ c: 'w2a', k: 'ratten', u: S.map(u => u.id), b: e.id, q }); I.flag([e.cx, e.cy], 0xff9a3c); play('order'); if (!q) I.cancel(); return true;
}
// Meldungen und Klänge, alles aus dem vorhandenen Bestand. Gleiches höchstens alle paar Sekunden
export function w2aNews(H) {
  const { W, a } = H, me = a.me, E = a.ears; if (!W.w2a) return; const mine = p => p === me && me >= 0, N = H.w2n ||= {}, once = (k, n) => { if (W.t >= (N[k] ?? -1) && (N[k] ?? 0) - W.t < 9e3) { N[k] = W.t + n; return true; } return false; }, at = (k, u, g, n = 2) => { if (u && !(u.lu && a.view.hid(u)) && once(k + 'S', n)) E.at(k, u.x ?? u.cx, u.y ?? u.cy, g); }, id = i => W.id.get(i);
  if (N.W !== W) { H.w2n = { W, n: W.nacht }; return; }
  if (W.nacht && !N.n && me >= 0) { if (W.P[me].f === 47) H.toast(t('w2aNight')); else if (W.P.some(p => p.alive && p.f === 47 && W.foe(me, p.i))) H.toast(t('w2aNightFoe')); } N.n = W.nacht;
  for (const e of W.ev) switch (e[0]) {
    case 'wolke': if (!e[1] && once('wo', 3)) E.at('awood', e[2], e[3], .5); break; case 'rauch': E.at('douse', e[3], e[4], .7); if (mine(e[1])) H.dirty(); break;
    case 'wurz': at('tree', id(e[1]), .25, 8); break; case 'wurzel': at('snap', id(e[1]), .5); break; case 'dolch': at('armor', id(e[1]), .6); break; case 'welle': at('horn', id(e[1]), .5, 10); at('bwater', id(e[1]), .8); break;
    case 'klau': if (mine(e[1])) { if (once('coin', 6)) E.at('coin', e[5], e[6], .6); N.l = (N.l || 0) + e[4]; if (once('loot', 50)) { H.toast(t('w2aLoot', N.l, t(['food', 'wood', 'gold', 'stone'][e[3]]))); N.l = 0; } } else if (mine(e[2]) && once('thief', 200)) { H.alert(t('w2aThief'), { i: 'gold', c: 'bad', x: e[5], y: e[6] }); play('warn'); } break;
    case 'wache': if (mine(e[1]) && once('guard', 80)) H.toast(t('w2aGuard'), 'bad'); break;
    case 'ratten': if (mine(e[1])) { H.toast(t('w2aRatOk')); H.dirty(); } else if (mine(e[6]) && once('rat', 120)) { H.alert(t('w2aRatMe'), { i: 'ratten', c: 'bad', x: e[4], y: e[5] }); play('warn'); } break; case 'rattenweg': if (mine(e[1]) && once('ratend', 60)) H.toast(t('w2aRatEnd')); break;
    case 'entdeckt': if (mine(e[1])) H.alert(t('w2aFound'), { i: 'eye', x: e[3], y: e[4] }); else if (id(e[2])?.p === me) H.alert(t('w2aFound'), { i: 'eye', c: 'bad', x: e[3], y: e[4] }); break;
    case 'grabein': if (id(e[2])?.p === me) H.dirty(); break; case 'auferst': { const b = id(e[3]); if (b && a.view.seesB(b) && once('rise', 10)) E.at('dig', b.cx, b.cy, .6); if (mine(e[1])) { H.dirty(); if (once('riseT', 600)) H.toast(t('w2aRise')); } break; }
  }
  if (me >= 0 && W.t % 50 === 0 && W.P[me].f === 49) { const b = W.B.find(b => b.p === me && b.grab?.length && !b.grZ && !b.dead); if (b && W.t >= b.grN && once('full', 900)) { const p = W.P[me]; if (p.pop + UNITS[b.grab[0]].pop > p.cap || !W.can(p, riseCost(W, p, b.grab[0]))) H.toast(t('w2aFull'), 'bad'); } }
}
