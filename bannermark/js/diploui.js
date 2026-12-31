// Diplomatie im Bild: Knopf mit laufenden Verträgen, Fenster (Mitspieler, Rohstoffe senden, Verhandeln, offene Angebote), Meldungen und Sprüche. Regeln: diplo.js, Texte: diptext.js
import { RES, COLORS, FACTIONS } from './data.js'; import { svg, crest } from './icons.js'; import { t, tx, lang } from './lang.js'; import { TRAITS } from './persona.js'; import { play } from './audio.js'; import { hash } from './num.js'; import { mmss, esc, morph, RESN } from './ui.js'; import { LINES } from './diptext.js';
import { DIP, pactOf, partners, repOf, trust, might, solid, why, judge, voice, won } from './diplo.js';
const HZ = 10, $ = s => document.querySelector(s), N = [100, 250, 500, 1e6], K = [50, 100, 250, 500], S = { q: -1, n: 100, term: 0, r: 2, k: 100, sure: -1, sig: '' }, good = v => (v ? `${Math.round(v[1])} ${tx(RESN[v[0]])}` : '');
const box = () => $('#dipw'), live = ui => ui.a.me >= 0 && ui.p.alive && !ui.W.over, others = ui => ui.W.P.filter(q => q.i !== ui.a.me && !q.wild), left = (W, r) => { const e = r.q || r.T; return e ? mmss((e - W.t) / HZ) : ''; };
// Verhältnis zu einem Mitspieler: [Art, Vertrag]
const state = (ui, q) => { if (!q.alive) return ['out', null]; if (q.team === ui.p.team) return ['team', null]; const r = pactOf(ui.W, ui.p.team, q.team); return [r ? r.k : 'war', r]; }, IC = { war: 'attack', truce: 'peace', ally: 'people', team: 'shield', out: 'skull' };
const badge = (ui, q) => { const [k, r] = state(ui, q), e = r && left(ui.W, r); return `<span class="dst ${k}">${svg(IC[k])}<b>${t('dip_' + k)}</b>${e ? `<i>${r.q ? t('dipEndsIn', e) : e}</i>` : ''}</span>`; };
const mine = (ui, o) => o.b === ui.a.me || (o.k !== 'aid' && ui.W.P[o.b].team === ui.p.team && ui.W.P[o.b].ai < 0);      // Angebote an mich oder an einen Menschen meines Teams
const text = o => [o.k === 'tribute' ? t('dipDoTrib') : o.k === 'aid' ? t('dipDoAid') : t('dip_' + o.k)];
export const dipOpen = () => !box().hidden;
export function dipShow(ui, i = -1) {
  if (ui.a.me < 0) return; const L = others(ui).filter(q => q.alive); if (!L.length) return; ui.a.inp.cancel(); ui.a.home.hide(); if (i >= 0) S.q = i; if (!L.some(q => q.i === S.q)) S.q = (L.find(q => ui.W.ally(ui.a.me, q.i)) || L[0]).i; S.sure = -1; S.sig = ''; ui.el.tip.hidden = true;
  const E = box(); E.hidden = false; E.innerHTML = `<div class="sheet" role="dialog" aria-label="${t('dipT')}"><header><h2>${svg('peace')}${t('dipT')}</h2><button class="btn x" data-a="dip:x" aria-label="${t('back')}">${svg('cancel')}</button></header><div class="body"></div></div>`; E.onclick = e => { if (e.target === E) dipHide(); }; dipDraw(ui, true); ui.tools();
}
export function dipHide() { const E = box(); if (E.hidden) return false; E.hidden = true; E.innerHTML = ''; S.sig = ''; return true; }
// Knopf und laufende Verträge oben rechts
export function dipBar(ui) {
  const E = $('#dipb'), W = ui.W; if (!W.dip || ui.a.me < 0 || !ui.p.alive || !others(ui).some(q => q.alive)) { E.hidden = true; if (ui.a.me < 0 || !ui.p?.alive) dipHide(); return; } E.hidden = false; const n = W.dip.off.filter(o => mine(ui, o)).length;
  const h = `<button class="dbt${dipOpen() ? ' act' : ''}" data-a="dip:open" data-t="${t('dipB')}">${svg('peace')}<b>${t('dipT')}</b>${n ? `<em>${n}</em>` : ''}</button>${partners(W, ui.p.team).map(([U, r]) => { const q = voice(W, U), e = left(W, r); return q ? `<button class="dch ${r.k}${e && (r.q || r.T) - W.t < 600 ? ' soon' : ''}" data-a="dip:at.${q.i}" data-t="${esc(`${t('dip_' + r.k)}: ${q.name}`)}" style="--c:${COLORS[q.color]}"><i></i><span>${esc(q.name)}</span>${svg(IC[r.k])}<b>${e}</b></button>` : ''; }).join('')}`;
  if (h !== ui.dipS || !E.firstChild) { ui.dipS = h; morph(E, h); } for (const x of ui.al) if (x.dip && !W.dip.off.some(o => o.id === x.dip) && !x.gone) drop(ui, x);
}
const drop = (ui, x) => { const i = ui.al.indexOf(x); if (i >= 0) ui.al.splice(i, 1); x.el.remove(); };
// Schalter mit Grund, falls er nicht geht, und bei Computern mit der Aussicht auf Erfolg
function deal(ui, q, k, a = {}) {
  const w = why(ui.W, ui.a.me, q.i, k), V = k === 'aid' ? q : voice(ui.W, q.team, q.i), j = !w && a.o !== false && V?.ai >= 0 && ['truce', 'ally', 'tribute', 'aid'].includes(k) ? judge(ui.W, { k, a: ui.a.me, b: V.i, pay: a.pay || null, ask: a.ask || null }, V.i) : null;
  return `<button class="dbtn ${a.c || ''}" data-a="dip:${k}.${q.i}" ${w ? 'disabled' : ''}>${svg(a.i)}<span><b>${a.t || t(a.l)}</b><small>${w ? t(w) : t(a.l + 'D')}</small>${j ? `<small class="${j.ok ? 'ok' : 'bad'}">${j.ok ? t('dipWill') : t('dipWont', t(j.why))}</small>` : ''}</span></button>`;
}
const seg = (k, L, on) => `<div class="seg" role="group">${L.map(([v, l]) => `<button data-a="dip:${k}.${v}" class="${v === on ? 'act' : ''}" aria-pressed="${v === on}">${l}</button>`).join('')}</div>`;
function offers(ui) {
  const D = ui.W.dip, L = D ? D.off.filter(o => mine(ui, o) || o.a === ui.a.me) : []; return L.length ? `<section class="doff"><h3>${t('dipOpenT')}</h3>${L.map(o => { const me = o.a === ui.a.me, q = ui.W.P[me ? o.b : o.a], v = [text(o), o.pay && (me ? t('dnWants', good(o.pay)) : t('dnPays', good(o.pay))), o.ask && (me ? t('dnPays', good(o.ask)) : t('dnWants', good(o.ask)))].filter(Boolean).join(' · '); return `<div class="dof" style="--c:${COLORS[q.color]}"><i></i><span><b>${esc(q.name)}</b> ${esc(v)}<small>${me ? t('dipWaitA') : t('dipLeft', mmss((o.T - ui.W.t) / HZ))}</small></span>${me ? `<button class="btn" data-a="dip:pull.${o.id}">${t('dipPull')}</button>` : `<button class="btn go" data-a="dip:yes.${o.id}">${t('dipYes')}</button><button class="btn" data-a="dip:no.${o.id}">${t('dipNo')}</button>`}</div>`; }).join('')}</section>` : '';
}
function facts(ui, q) {
  const W = ui.W, T = ui.p.team, U = q.team; if (!W.dip) return ''; const v = trust(W, U, T), m = v < -40 ? 0 : v < -12 ? 1 : v < 12 ? 2 : v < 40 ? 3 : 4, k = (might(W, U) + 3) / (might(W, T) + 3), s = k < .45 ? 0 : k < .8 ? 1 : k < 1.25 ? 2 : k < 2.2 ? 3 : 4, rep = Math.round(repOf(W, U)), sh = W.dip.shame[U] > W.t;
  const f = (l, x, c = '', tip = '') => `<div class="${c}" ${tip ? `data-t="${esc(tip)}"` : ''}><small>${l}</small><b>${x}</b></div>`; return `<div class="dfs">${U === T ? '' : (q.ai >= 0 ? f(t('dipMood'), t('dipM' + m), 'm' + m) : '') + f(t('dipMight'), t('dipS' + s), 's' + s)}${f(t('dipRep'), `<span class="bar" style="--p:${rep}%"><i></i><span>${rep}</span></span>`, '', t('dipRepD', rep))}${f(t('dipKept'), W.dip.done[U] || 0)}${f(t('dipBroke2'), W.dip.brk[U] || 0, W.dip.brk[U] ? 'm0' : '')}</div>${sh ? `<p class="dshame">${svg('skull')}${t('dipShameN', mmss((W.dip.shame[U] - W.t) / HZ))}</p>` : ''}`;
}
function page(ui) {
  const W = ui.W, p = ui.p, D = W.dip, q = W.P[S.q], [k, r] = state(ui, q), ok = live(ui) && q.alive, can = ok && (D || q.team === p.team), ally = W.ally(ui.a.me, q.i), terms = S.term ? [S.r, S.k] : null, tr = q.ai >= 0 ? TRAITS[q.trait] : null;
  let h = `<div class="dhd" style="--c:${COLORS[q.color]}">${crest(q.f, COLORS[q.color])}<div><h3>${esc(q.name)}</h3><small>${tx(FACTIONS[q.f].n)} · ${tr ? `${tx(tr.n)}` : t('dipHuman')}</small></div>${badge(ui, q)}</div>${facts(ui, q)}`;
  if (k === 'ally') h += `<p class="dnote">${solid(W, r) ? t('dipSolidOk') : r.q ? t('dipEndsIn', left(W, r)) : t('dipSolidIn', mmss((r.t0 + DIP.solid - W.t) / HZ))}</p>`; if (k === 'team' && D) h += `<p class="dnote">${t('dipTeamD')}</p>`; if (!q.alive) return h;
  h += `<section class="dsend"><h3>${svg('sack')}${t('dipSend')}</h3><div class="seg" role="group" aria-label="${t('giveA')}">${N.map(n => `<button data-a="giveN:${n}" class="${n === S.n ? 'act' : ''}" aria-pressed="${n === S.n}">${n > 1e5 ? t('giveAll') : n}</button>`).join('')}</div><div class="dres">${RES.map((x, i) => { const have = Math.floor(p.res[i]), n = Math.min(S.n, have), l = esc(t('giveB', tx(RESN[i]), q.name)); return `<button data-a="send:${q.i}.${i}" ${n < 1 || !can ? 'disabled' : ''} aria-label="${l}">${svg(x)}<span><b>${n < 1 ? tx(RESN[i]) : `${n} ${tx(RESN[i])}`}</b><small>${n < 1 ? t('dipNil') : t('dipGets', Math.floor(n * .9))}</small></span></button>`; }).join('')}</div><p class="dim">${t('dipSendD')}${D && q.team !== p.team ? ' ' + t('dipSendW') : ''}</p></section>`;
  if (!D) return h; const choose = `<div class="dres sm">${RES.map((x, i) => `<button data-a="dip:r.${i}" class="${S.r === i ? 'act' : ''}" aria-pressed="${S.r === i}" aria-label="${tx(RESN[i])}">${svg(x)}</button>`).join('')}</div>${seg('k', K.map(n => [n, n]), S.k)}`;
  if (k !== 'team') {
    h += `<section><h3>${svg('peace')}${t('dipDeal')}</h3>`; if (k === 'war') h += `<div class="dterm"><span>${t('dipTerm')}</span>${seg('term', [0, 1, 2].map(i => [i, t('dipTerm' + i)]), S.term)}${S.term ? choose : ''}</div>`;
    h += '<div class="dacts">'; if (k === 'war') h += deal(ui, q, 'truce', { i: 'peace', l: 'dipDoTruce', pay: S.term === 1 ? terms : null, ask: S.term === 2 ? terms : null, t: S.term ? `${t('dipDoTruce')} (${S.term === 1 ? '−' : '+'}${S.k} ${tx(RESN[S.r])})` : '' }); if (k === 'war' && S.term === 2) h += deal(ui, q, 'tribute', { i: 'attack', l: 'dipDoTrib', ask: terms });
    if (k !== 'ally') h += deal(ui, q, 'ally', { i: 'people', l: 'dipDoAlly' }); if (r) h += deal(ui, q, 'end', { i: 'clock', l: 'dipDoEnd' }) + deal(ui, q, 'break', { i: 'skull', l: 'dipDoBreak', c: 'danger', t: S.sure === q.i ? t('dipSure') : '' }); h += '</div></section>';
  }
  if (ally) h += `<section><h3>${svg('sack')}${t('dipDoAid')}</h3><div class="dterm">${choose}</div><div class="dacts">${deal(ui, q, 'aid', { i: 'sack', l: 'dipDoAid', ask: [S.r, S.k] })}</div></section>`;
  return h;
}
export function dipDraw(ui, force) {
  const E = box(); if (E.hidden) return; if (ui.a.me < 0 || !ui.p.alive) { dipHide(); return; } const L = others(ui), D = ui.W.dip, V = L.slice().sort((a, b) => b.alive - a.alive || (b.team === ui.p.team) - (a.team === ui.p.team) || a.i - b.i).filter(q => D || q.team === ui.p.team); if (!V.some(q => q.i === S.q)) { if (!V.length) return dipHide(); S.q = V[0].i; }
  const h = `${offers(ui)}<div class="dcols"><div class="dlist" role="tablist">${V.map(q => `<button role="tab" data-a="dip:pick.${q.i}" aria-selected="${q.i === S.q}" class="drow ${q.i === S.q ? 'act' : ''} ${q.alive ? '' : 'dead'}" style="--c:${COLORS[q.color]}">${crest(q.f, COLORS[q.color])}<span><b>${esc(q.name)}</b><small>${tx(FACTIONS[q.f].n)}</small></span>${badge(ui, q)}</button>`).join('')}</div><div class="dpage">${page(ui)}</div></div>${D ? `<div class="drule"><h3>${svg('star')}${t('dipRulesT')}</h3><p>${t('dipRules')}</p></div>` : ''}`; if (h === S.sig && !force) return; S.sig = h; morph(E.querySelector('.body'), h);
}
// Knöpfe des Fensters und der Angebots-Meldung. Rückgabe: war es einer von uns?
export function dipDo(ui, k, v) {
  if (k === 'give') { dipOpen() ? dipHide() : dipShow(ui, others(ui).find(q => q.alive && ui.W.ally(ui.a.me, q.i))?.i ?? -1); ui.tools(); return true; } if (k === 'giveN') { S.n = +v; dipDraw(ui); return true; }
  if (k === 'send') { const [to, r] = v.split('.').map(Number), n = Math.floor(Math.min(S.n, ui.p.res[r])); if (n < 1) { play('no'); ui.why('poor'); return true; } return run(ui, { c: 'give', to, r, n }); } if (k !== 'dip') return false;
  const [w, x] = v.split('.'), i = +x; if (w !== 'break') S.sure = -1;
  if (w === 'open') dipOpen() ? dipHide() : dipShow(ui); else if (w === 'x') dipHide(); else if (w === 'at') dipShow(ui, i); else if (w === 'pick') { S.q = i; dipDraw(ui); box().querySelector('.dpage')?.scrollIntoView?.({ block: 'nearest' }); } else if (w === 'term') { S.term = i; dipDraw(ui); } else if (w === 'r') { S.r = i; dipDraw(ui); } else if (w === 'k') { S.k = i; dipDraw(ui); }
  else if (w === 'yes' || w === 'no' || w === 'pull') { for (const a of [...ui.al]) if (a.dip === i) drop(ui, a); run(ui, { c: 'dip', k: w, id: i }); }
  else if (w === 'break' && S.sure !== i) { S.sure = i; dipDraw(ui); } else { S.sure = -1; const T = [S.r, S.k]; run(ui, { c: 'dip', k: w, to: i, ...(w === 'truce' && S.term === 1 ? { pay: T } : (w === 'truce' && S.term === 2) || w === 'tribute' || w === 'aid' ? { ask: T } : {}) }); } dipBar(ui); return true;
}
function run(ui, a) { const q = ui.a.cmd(a); if (q && !q.ok) { play('no'); ui.why(q.why || 'no'); } else play('order'); dipDraw(ui); return true; }

// ---------- Meldungen und Sprüche ----------
const said = new WeakMap();
// Satz des Computers p zu einem Anlass, für alle Geräte gleich; höchstens einer je Spieler alle 20 s, Verrat immer
function line(ui, p, k) { const W = ui.W, Q = W.P[p]; if (!Q || Q.ai < 0) return ''; const m = said.get(W) || {}; said.set(W, m); if (k !== 'break' && k !== 'hurt' && k !== 'ask' && k !== 'demand' && k !== 'aid' && W.t - (m[p] ?? -1e9) < 200) return ''; m[p] = W.t; const L = (LINES[Q.trait] || LINES[0])[k], x = tx(L[Math.floor(hash(W.cfg.seed | 0, W.t, p, 31) * L.length)]); return lang === 'de' ? `„${x}“` : `“${x}”`; }
function tell(ui, s, o, p = -1, k = '') { ui.alert(s, o); const l = p >= 0 && line(ui, p, k); if (l) ui.al[0].el.querySelector('span').insertAdjacentHTML('beforeend', `<q>${esc(ui.nm(p))}: ${esc(l)}</q>`); return ui.al[0]; }
export function dipNews(ui) {
  const W = ui.W, me = ui.a.me; if (!W.dip) return; const T = me >= 0 ? W.P[me].team : -1, us = i => W.P[i]?.team === T, col = i => COLORS[W.P[i]?.color], nm = i => ui.nm(i);
  for (const e of W.ev) {
    if (e[0] === 'gift') { if (e[1] === me && W.P[e[2]].ai >= 0) { const l = line(ui, e[2], 'thanks'); if (l) ui.alert(`${nm(e[2])}: ${l}`, { i: 'chat', c: 'say', col: col(e[2]), ms: 7000 }); } continue; } if (e[0] !== 'dip') continue; const [, k, a, b, x, y, z, v] = e;
    if (k === 'offer') { const o = { k: y, pay: z, ask: v }; if (b !== me) continue; const s = y === 'tribute' ? t('dnAskT', nm(a), good(v)) : y === 'aid' ? t('dnAskAid', nm(a), good(v)) : t('dnOffer', nm(a), [t('dip_' + y), z && t('dnPays', good(z)), v && t('dnWants', good(v))].filter(Boolean).join(' · ')); const q = tell(ui, s, { i: IC[o.k] || 'sack', c: 'gold ask dipa', col: col(a), ms: DIP.offer * 100 }, a, y === 'aid' ? 'aid' : v ? 'demand' : 'ask'); q.dip = q.ask = x; q.text = 'dip' + x; q.el.dataset.a = `dip:at.${a}`; q.el.querySelector('span').insertAdjacentHTML('beforeend', `<div class="goods"><button class="yes" data-a="dip:yes.${x}">${svg('ok')}${t('dipYes')}</button><button data-a="dip:no.${x}">${svg('cancel')}${t('dipNo')}</button></div>`); play('warn'); }
    else if (k === 'no') { if (b === me) tell(ui, y ? t('dnNo', nm(a), t(y)) : t('dnNo0', nm(a)), { i: 'cancel', col: col(a) }, y === 'dipLapsed' ? -1 : a, 'no'); }
    else if (k === 'truce' || k === 'ally') { const m = us(a) ? b : us(b) ? a : -1, C = k === 'truce' ? 'truce' : 'ally'; if (m >= 0) { tell(ui, k === 'truce' ? t('dnTruceM', nm(m), mmss((pactOf(W, W.P[a].team, W.P[b].team)?.T - W.t) / HZ || 0)) : t('dnAllyM', nm(m)), { i: IC[k], c: 'ok', col: col(m), ms: 11000 }, m, C); play('tech'); } else tell(ui, t(k === 'truce' ? 'dnTruce' : 'dnAlly', nm(a), nm(b)), { i: IC[k], col: col(a) }, k === 'ally' ? b : -1, C); }
    else if (k === 'pay') { if (b === me) ui.alert(t('dnGot', nm(a), good([x, y])), { i: RES[x], c: 'gold' }); else if (a === me) ui.alert(t('dnPaid', nm(b), good([x, y])), { i: RES[x] }); }
    else if (k === 'quit') ui.alert(us(a) ? t('dnQuitM', nm(b)) : us(b) ? t('dnQuitU', nm(a)) : t('dnQuit', nm(a), nm(b)), { i: 'clock', c: us(b) ? 'bad' : '', col: col(a), ms: 11000 });
    else if (k === 'break') { const c = us(a) || us(b); tell(ui, us(a) ? t('dnBreakM', nm(b)) : us(b) ? t('dnBreakU', nm(a)) : t('dnBreak', nm(a), nm(b)), { i: 'skull', c: c ? 'bad' : '', col: col(a), ms: 14000 }, us(a) ? b : a, us(a) ? 'hurt' : 'break'); if (us(b)) play('alarm'); }
    else if (k === 'last') ui.alert(t('dnLast', nm(a), nm(b)), { i: 'attack', c: 'bad', ms: 14000 }); else { const m = us(a) ? b : us(b) ? a : -1; if (m < 0) continue; if (k === 'warn') { if (x > 0) ui.alert(t('dnWarn', nm(m), x), { i: 'clock', c: 'gold', col: col(m) }); } else if (k === 'solid') ui.alert(t('dnSolid', nm(m)), { i: 'people', c: 'ok', col: col(m) }); else if (k === 'end') { ui.alert(t('dnEnd', nm(m)), { i: 'attack', c: 'bad', col: col(m), ms: 11000 }); play('warn'); } }
  }
  if (dipOpen() || W.ev.some(e => e[0] === 'dip')) ui.dirty();
}
// Schluss: hat p gewonnen (auch als gefestigter Verbündeter)? Und mit wem gemeinsam?
export { won }; export const wonWith = W => { const A = W.over?.also; return A == null ? '' : W.P.filter(p => p.team === A || p.team === W.over.team).map(p => p.name).join(', '); };
