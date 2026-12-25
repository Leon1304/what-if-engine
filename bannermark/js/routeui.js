// Handelsposten in der Bedienung: Rohstoffkarten, Ausbau zur Eisenbahn, Restzeit bis zur nächsten Kutsche, Frage nach der Einnahme, aufsteigende Zahl bei jeder Lieferung (Regeln: route.js).
import { RES, COLORS } from './data.js'; import { svg } from './icons.js'; import { t, tx } from './lang.js'; import { RAIL, XPR, good, lineOf, load, eta, railWhy } from './route.js';
const NAME = [['Nahrung', 'Food'], ['Holz', 'Wood'], ['Gold', 'Gold'], ['Stein', 'Stone'], ['Erfahrung', 'Experience']], ic = r => (r === XPR ? 'home' : RES[r]), mmss = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;
export const goodName = r => tx(NAME[r]);
const car = l => t(l.kind === 'sea' ? (l.lv ? 'rtSteam' : 'rtShip') : l.lv ? 'rtTrain' : 'rtCoach'), choices = W => (W.home ? [0, 1, 2, 3, XPR] : [0, 1, 2, 3]);
// Ertrag je Halt, falls r gewählt wäre
const yields = (W, l, b, p, r) => { const o = b.good; b.good = r; const n = load(W, l, b, p); b.good = o; return n; };
export function cards(ui, L) {
  const { a, W, p } = ui, b = L[0], o = Array(15).fill(null), l = lineOf(W, b); if (a.me < 0 || !p.alive || W.over || b.own !== a.me || !l) return o; const mine = L.filter(q => q.t === 'mark' && q.own === a.me), now = good(W, b);
  choices(W).forEach((r, i) => { const n = yields(W, l, b, p, r); o[i] = { icon: ic(r), badge: '+' + n, n: goodName(r), d: t(r === XPR ? 'rtPickX' : 'rtPick', n), act: r === now, on: () => { for (const q of mine) a.cmd({ c: 'route', b: q.id, r }); ui.dirty(); } }; });
  if (l.kind !== 'fix' && !l.lv) { const why = railWhy(W, a.me, b); o[5] = { icon: l.kind === 'sea' ? 'steamer' : 'rail', n: t(l.kind === 'sea' ? 'rtToSteam' : 'rtToRail'), d: t(l.kind === 'sea' ? 'rtToSteamD' : 'rtToRailD'), d2: t('rtAll', l.posts.length), cost: RAIL.cost, time: RAIL.time, needAge: RAIL.age, why: why === 'max' ? 'upBusy' : why || '', hot: !why, on: () => a.cmd({ c: 'rail', b: b.id }) }; }
  return o;
}
export function info(ui, b) {
  const { a, W } = ui, l = lineOf(W, b); if (!l) return ''; const s = eta(W, b) / 10, mine = b.own === a.me, own = W.P[b.own], r = good(W, b), stuck = l.kind === 'land' && l.cars.every(c => c.b > 5);
  let h = `<p class="st"><span data-t="${t('rtNext', car(l))}">${svg(l.kind === 'sea' ? (l.lv ? 'steamer' : 'ship') : l.lv ? 'rail' : 'coach')}<b>${stuck ? '–' : mmss(s)}</b><small>${t(stuck ? 'rtStuck' : 'rtNext', car(l))}</small></span>${own && (mine || W.ally(a.me, b.own)) ? `<span data-t="${goodName(r)}">${svg(ic(r))}<b>+${load(W, l, b, own)}</b></span>` : ''}</p>`;
  if (l.up) { const k = 1 - (l.up - W.t) / (RAIL.time * 10); h += ui.bar(k, 1, `${t(l.kind === 'sea' ? 'rtToSteam' : 'rtBuild')} · ${Math.floor(k * 100)} %`, 'go'); } return h + `<p class="dim">${t(mine ? 'rtMine' : 'rtFree')}</p>`;
}
// Gleich nach der Einnahme: Was soll die Kutsche bringen? Bleibt die Antwort aus, kommt Gold
export function ask(ui, b) {
  const { W, p } = ui, l = lineOf(W, b); if (!l) return; done(ui, b.id); ui.alert(t('rtAsk'), { i: 'mark', c: 'gold ask', ms: 22000 }); const x = ui.al[0], el = x.el; x.text = 'ask' + b.id; x.ask = b.id; x.x = b.cx; x.y = b.cy; el.querySelector('span').insertAdjacentHTML('beforeend', `<div class="goods">${choices(W).map(r => `<button data-a="good:${b.id},${r}" data-t="${goodName(r)}" aria-label="${goodName(r)}">${svg(ic(r))}<b>+${yields(W, l, b, p, r)}</b></button>`).join('')}</div>`); ui.a.mini.ping(b.cx, b.cy, '#ffd97a');
}
export function done(ui, id) { for (const x of [...ui.al]) if (x.ask === id) { ui.al.splice(ui.al.indexOf(x), 1); x.el.remove(); } }
export function pick(ui, v) { const [id, r] = v.split(',').map(Number); ui.a.cmd({ c: 'route', b: id, r }); done(ui, id); ui.toast(t('rtChosen', goodName(r)), 'ok'); ui.dirty(); }
export function event(ui, e) {
  const { a, W } = ui, me = a.me, b = id => W.id.get(id), col = p => COLORS[W.P[p]?.color];
  if (e[0] === 'mark') { if (e[1] === me) { const i = ui.al.findIndex(x => x.text === ui.who('mark', me)); if (i >= 0) ui.al.splice(i, 1)[0].el.remove(); ask(ui, b(e[2])); } else if (e[3] === me) done(ui, e[2]); }
  else if (e[0] === 'cargo') { if (e[1] !== me || !a.opt.nums) return; const q = b(e[2]), P = ui.pend ||= new Map(); ui.flyT ||= new Map(); if (q) P.set('m' + q.id, { k: 'm' + q.id, n: e[4], r: e[3], ic: ic(e[3]), x: q.cx, y: q.cy, h: a.view.roof(q), dx: 0, at: performance.now() }); }
  else if (e[0] === 'rails') { const q = b(e[2]), s = W.lines[e[3]]?.kind === 'sea'; ui.alert(ui.who(s ? 'rtSt' : 'rtRl', e[1]), { i: s ? 'steamer' : 'rail', x: q?.cx, y: q?.cy, col: col(e[1]), c: e[1] === me ? 'ok' : '' }); }
  else if (e[0] === 'railed') { const s = W.lines[e[2]]?.kind === 'sea'; ui.alert(t(s ? 'rtDoneS' : 'rtDone'), { i: s ? 'steamer' : 'rail', c: 'gold' }); }
}
