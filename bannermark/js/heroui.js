// Knöpfe und Anzeigen für den Kundschafter-Helden und die eroberbaren Orte: Helden-Knopf, Fähigkeiten im Befehlsfeld, Wahl beim Aufstieg, Auswahlfeld, Meldungen. Gerechnet wird in hero.js und places.js
import { windCards, windInfo, windName } from './himmelui.js';
import { UNITS, BUILDINGS, COLORS, hero } from './data.js'; import { ABIL, PICKS, HERO, HERO_MAX, heroUnit, openPick, hasAbil, abilCd, shotAt } from './hero.js'; import { heartInfo } from './riese_ui.js'; import { PLACE, isPlace } from './places.js'; import { stadtInfo, MARKE } from './stadtui.js';
import { tight } from './room.js'; import { svg } from './icons.js'; import { t, tx } from './lang.js'; import { play } from './audio.js'; import { dist } from './num.js'; import { unitDesc } from './nation.js';
const HZ = 10, esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])), secs = (W, T) => Math.max(0, Math.ceil((T - W.t) / HZ));
const has = H => H.a.me >= 0 && H.p?.alive && H.p.hero && !H.W.over, left = (W, p, k) => secs(W, p.hero.cd[k] || 0);
// Beschreibung mit der Abklingzeit, wie sie für diesen Spieler gilt
const about = (p, k) => `${tx(ABIL[k].d)}. ${t('heroCdD', Math.round(abilCd(p, k) / HZ))}`;
// Erfahrung innerhalb der laufenden Stufe
const xpBar = (H, h) => (h.lv >= HERO_MAX ? H.bar(1, 1, t('heroMax'), 'go') : H.bar(h.xp - HERO.need[h.lv - 1], HERO.need[h.lv] - HERO.need[h.lv - 1], t('heroXp', Math.floor(h.xp - HERO.need[h.lv - 1]), HERO.need[h.lv] - HERO.need[h.lv - 1]), 'go'));

// ---------- Dauerhafter Knopf in der Schnellleiste ----------
export function heroBtn(H) {
  if (!has(H)) return ''; const { W, p } = H, h = p.hero, u = heroUnit(W, p), back = !u && p.back ? secs(W, p.back) : 0; if (!u && !back) return ''; const k = u?.t || 'pathf', f = u ? Math.max(0, Math.min(1, u.hp / p.st[k].hp)) : 0, n = u ? ['cry', 'camp', 'ambush', 'shot'].filter(q => hasAbil(p, q) && !left(W, p, q)).length : 0, pick = openPick(p) >= 0;
  const say = u ? `${t('heroLife', Math.ceil(u.hp), Math.round(p.st[k].hp))}${n ? `. ${t(n > 1 ? 'heroReadyN' : 'heroReady', n)}` : ''}` : t('heroBack', back);
  return `<button class="rd hero${pick ? ' hot' : ''}${u ? '' : ' gone'}" data-a="hero:0" data-t="${esc(`${tx(UNITS[k].n)} (U). ${t('heroLvl', h.lv)}. ${say}${pick ? `. ${t('heroChoose')}` : ''}`)}" aria-label="${t('heroBtn')}" style="--h:${Math.round(f * 100)}%"><i class="hp ${f > .6 ? 'hi' : f > .3 ? 'mi' : 'lo'}"></i>${H.uImg(k)}${u ? '' : `<b>${back}</b>`}<em>${pick ? '!' : h.lv}</em>${n ? `<s>${'<q></q>'.repeat(n)}</s>` : ''}</button>`;
}
// Knopf und Taste U: Helden auswählen und zeigen; eine offene Wahl kommt wieder zum Vorschein
export function heroGo(H) { if (!has(H)) return; const { a, W, p } = H, u = heroUnit(W, p); H.later = 0; if (!u) { H.toast(p.back ? t('heroBack', secs(W, p.back)) : t('heroGone')); return; } if (u.in) { const b = W.id.get(u.in); if (b && b.p === a.me) { a.select([b.id]); a.center(b); } play('sel'); return; } a.select([u.id]); a.center(u); play('sel'); }

// ---------- Wahl beim Aufstieg ----------
// Am Handy öffnet sie erst der Tipp auf den Heldenknopf („!“), sonst läge sie über Bedienteilen
export function heroChoice(H) {
  let E = H.pickEl; if (!E) { E = H.pickEl = document.createElement('div'); E.id = 'hpick'; E.className = 'pan'; E.hidden = true; document.querySelector('#dock').after(E); H.el.hpick = E; } if (H.later == null) H.later = tight() ? 1 : 0; const i = has(H) ? openPick(H.p) : -1, on = i >= 0 && !H.later; E.hidden = !on; if (!on) return;
  H.put('hpick', `<h4>${t('heroLvl', PICKS[i].lv)}: ${t('heroPickT')}<button class="x" data-a="herolater:0" aria-label="${t('heroLater')}" data-t="${t('heroLater')}">×</button></h4><div>${PICKS[i].o.map((o, w) => `<button data-a="heropick:${w}" aria-label="${tx(o.n)}">${svg(o.icon)}<span><b>${tx(o.n)}</b>${tx(o.d)}</span></button>`).join('')}</div>`);
  // Unter Zeitalter und Ereignissen; auf niedrigen Bildschirmen so hoch, dass alles Platz hat
  let y = 6; for (const q of ['#age', '#goals', '#task', '#evs', '#hint']) { const r = document.querySelector(q)?.getBoundingClientRect(); if (r?.height) y = Math.max(y, r.bottom + 6); } E.style.top = Math.max(4, Math.min(y, innerHeight - E.offsetHeight - 6)) + 'px';
}
// Klicks aus ui.js do(): true = erledigt
export function heroDo(H, k, v) { if (k === 'hero') heroGo(H); else if (k === 'heropick') { H.a.cmd({ c: 'heroPick', w: +v }); play('tech'); } else if (k === 'herolater') H.later = 1; else return false; H.dirty(); return true; }

// ---------- Befehlsfeld ----------
// Drei Plätze, sobald der Held (allein oder im Heer) ausgewählt ist; dazu die Söldner im eigenen Lager
export function heroCards(H, o) {
  if (!has(H) || H.page) return o; const { a, W, p } = H, h = p.hero, S = a.units(), u = heroUnit(W, p);
  if (!S.length) { const b = a.blds(true)[0]; if (b?.t === 'pwind' && b.own === a.me) return windCards(H, o, b); if (b?.t === 'pmerc' && b.own === a.me) (b.off || []).forEach(([k, g], i) => { o[i] = { html: H.uImg(k), gold: g, ...H.sq(k), d: tx(unitDesc(k, p.f)), unit: k, cost: [0, 0, g, 0], why: p.res[2] < g ? 'poor' : '', on: () => a.cmd({ c: 'placeHire', b: b.id, i }) }; }); return o; }
  if (!u || !S.includes(u) || !o[6]) return o; const free = [2, 3, 4, 8, 12, 1].filter(i => !o[i]), put = c => { const i = free.shift(); if (i != null) o[i] = c; };
  const card = k => { const A = ABIL[k], s = left(W, p, k), n = tx(A.n), d = about(p, k); if (!hasAbil(p, k)) return put({ html: svg(A.icon) + `<em>${A.lv}</em>`, n, d: `${d}. ${t('heroFrom', A.lv)}`, why: 'heroLow', needLv: A.lv }); put({ html: svg(A.icon) + (s ? `<i class="cool" style="--p:${Math.round(s / (abilCd(p, k) / HZ) * 100)}%"></i><u>${s}</u>` : ''), n, d, why: s ? 'heroCd' : '', act: a.inp.mode?.c === 'h_' + k, on: () => (A.aim ? heroAim(H, k) : a.cmd({ c: 'hero', k })) }); };
  card('cry'); if (h.pick[0] >= 0) card(PICKS[0].o[h.pick[0]].k); else if (h.lv < 3) put({ html: svg('tent') + '<em>3</em>', n: `${tx(ABIL.camp.n)} / ${tx(ABIL.ambush.n)}`, d: t('heroPickD', 3), why: 'heroLow', needLv: 3 }); else put({ icon: 'star', hot: 1, s: t('s_learn'), n: t('heroPickT'), d: t('heroPickD', 3), on: () => { H.later = 0; H.dirty(); } }); card('shot'); return o;
}
function heroAim(H, k) { const a = H.a; a.inp.aimFor('h_' + k); H.hint(t(matchMedia('(pointer:coarse)').matches ? 'heroAimT' : 'heroAimH', tx(ABIL[k].n))); a.view.heroAim = () => { const c = a.inp.mode?.c, u = c === 'h_' + k && a.s && heroUnit(a.s.W, a.s.W.P[a.me]); if (!u) { a.view.heroAim = null; return null; } const m = a.inp.m, g = m?.in ? a.view.ground(m.x, m.y) : null; return { u, k, g }; }; }
// Zielklick aus input.js target(): true = war eine Fähigkeit des Helden
export function heroTarget(I, c, g) {
  if (!c?.startsWith?.('h_')) return false; const a = I.a, W = a.s.W, k = c.slice(2), u = heroUnit(W, W.P[a.me]); if (k === 'shot') { const e = shotAt(W, a.me, ...g); if (!e || (u && dist(u.x, u.y, e.x, e.y) > ABIL.shot.r)) { a.hud.why(e ? 'heroFar' : 'heroAim'); play('no'); return true; } }
  a.cmd({ c: 'hero', k, x: g[0], y: g[1] }); I.flag(g, 0xff9a3c); I.cancel(); return true;
}

// ---------- Auswahlfeld ----------
export function heroInfo(H, u) { const p = H.W.P[u.p], h = p?.hero; return h && hero(u.t) && u.p !== 'w' ? `<div class="hlv"><b>${t('heroLvl', h.lv)}</b>${u.p === H.a.me ? xpBar(H, h) : ''}</div>` : ''; }
export function placeInfo(H, b) {
  return placeLage(H, b) + stadtInfo(H, b);
}
function placeLage(H, b) {
  const { W, a } = H, team = W.P[a.me]?.team, own = b.own >= 0 ? W.P[b.own] : null, g = W.chests.some(c => c.pl === b.id && !c.got && c.g?.some(i => W.id.get(i) && !W.id.get(i).dead)); let s = b.own === a.me ? `<p class="good">${t('plMine')}</p>` : '';
  if (b.pr > 0 && b.cap >= 0) s += H.bar(b.pr, 100, `${t(b.cap === team ? 'plTake' : 'plLose')} · ${Math.floor(b.pr)} %`, b.cap === team ? 'go' : 'lo'); else if (b.st) s += `<p class="weak">${t('plFight')}</p>`; else if (g) s += `<p class="weak">${t('plGuard')}</p>`; else if (!own || own.team !== team) s += `<p>${t('plHow')}</p>`; if (b.t === 'adit') s += `<p>${t('aditHow')}</p>`;
  if (b.t === 'pwind') s += windInfo(H);
  if (b.t === 'pmerc' && b.own === a.me) s += `<p class="dim">${t(b.off?.length ? 'plMerc' : 'plMerc0', b.offT > W.t ? secs(W, b.offT) : 0)}</p>`; if (b.t === 'pherz') s += heartInfo(H); return s;
}

// ---------- Meldungen und Klänge ----------
export function heroNews(H) {
  const { W, a } = H, me = a.me, col = i => COLORS[W.P[i]?.color], E = a.ears; for (const e of W.ev) switch (e[0]) {
    case 'heroLv': if (e[1] === me) { H.later = tight() ? 1 : 0; const u = W.id.get(e[2]); H.alert(t('heroUp', e[3]) + (H.later && openPick(H.p) >= 0 ? `. ${t('heroTap')}` : ''), { i: 'star', c: 'gold', ...(u ? { x: u.x, y: u.y, ping: 0 } : {}) }); play('up'); H.dirty(); } break;
    case 'heroPick': if (e[1] === me) { H.toast(t('heroGot', tx(PICKS[e[2]].o[e[3]].n))); H.dirty(); } break;
    case 'heroUse': { const [, p, , k, x, y, X, Y] = e, snd = { cry: 'horn', camp: 'place', ambush: 'volley', shot: 'musk' }[k], v = E.at(snd, k === 'ambush' ? X : x, k === 'ambush' ? Y : y, .9); if (k === 'cry' && v > .1) E.cry('yell', x, y, { v: 1 }); if (p === me) H.dirty(); break; }
    case 'wind': if (me < 0 || W.ally(me, e[1]) || (W.places?.[0] && W.vis[me]?.[W.pf.cell(W.places[0].cx, W.places[0].cy + 2.8)] === 2)) H.alert(t('windSet', W.P[e[1]]?.name || '', windName(e[2])), { i: 'wind', c: e[1] === me ? 'ok' : '', ping: 0 }); H.dirty(); break;
    case 'place': { const [, p, id, was] = e, b = W.id.get(id); if (!b) break; const n = tx(BUILDINGS[b.t].n), o = { x: b.cx, y: b.cy, col: col(p) }; if (p === me) { H.alert(t('plGot', n), { i: b.t, c: 'ok', ...o }); play('mark'); } else if (was === me) { H.alert(t('plLost', n, W.P[p]?.name || ''), { i: b.t, c: 'bad', ...o }); play('warn'); } else if (me < 0 || W.vis[me]?.[W.pf.cell(b.cx, b.cy + 2.8)] === 2 || W.ally(me, p)) H.alert(t('plOther', W.P[p]?.name || '', n), { i: b.t, ...o, ping: 0 }); H.dirty(); break; }
  }
}
// Symbol auf der Minikarte: Schild in Besitzerfarbe mit dem Zeichen der Art
const MARK = { pmine: '#e8b93c', pquarry: '#c9c6bd', pmerc: '#b78cff', pspring: '#5fd0dc', pwatch: '#ff8a5a', pburg: '#ffd45e', adit: '#59d6f2', ptomb: '#f0cf6a', plight: '#fff2c0', pking: '#e0563c', pherz: '#ff5a3c', ...MARKE, pwind: '#7fe3e8' };
export function placeDot(g, b, x, y, col, s) {
  if (!isPlace(b.t)) return false; const r = Math.max(7.5, 2.5 * s); g.beginPath(); g.moveTo(x - r, y - r); g.lineTo(x + r, y - r); g.lineTo(x + r, y + r * .25); g.lineTo(x, y + r * 1.25); g.lineTo(x - r, y + r * .25); g.closePath(); g.fillStyle = col; g.fill(); g.lineWidth = 2; g.strokeStyle = '#1a110a'; g.stroke();
  g.beginPath(); g.arc(x, y - r * .2, r * .48, 0, 7); g.fillStyle = MARK[b.t]; g.fill(); g.lineWidth = 1.6; g.stroke(); return true;
}
