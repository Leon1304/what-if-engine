// Aufstieg in der Oberfläche: Karten (drei Vorteile, laufender Fortschritt, Abbrechen), Zeichen in der Auftragsliste, Aufgabe unter dem Zeitalter, Meldungen. Regeln in rise.js
import { AGES, BUILDINGS, LAST, PATHS, RES, STEP_TIME, WORKS } from './data.js'; import { riseWhy, seat, left, pace, PERK, HOLD } from './rise.js'; import { HZ } from './sim.js'; import { svg } from './icons.js'; import { t, tx } from './lang.js'; import { play } from './audio.js'; import { workDesc } from './nation.js';
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])), mmss = s => `${Math.floor(Math.max(0, s) / 60)}:${String(Math.floor(Math.max(0, s) % 60)).padStart(2, '0')}`, RN = [['Nahrung', 'food'], ['Holz', 'wood'], ['Gold', 'gold'], ['Stein', 'stone']], ICON = { mark: 'mark', kill: 'attack', chest: 'treasure', train: 'army', up: 'up' };
const coarse = () => matchMedia('(pointer:coarse)').matches;      // Finger: der erste Tipp erklärt den Vorteil, der zweite startet
const pct = r => Math.floor(r.w / r.W * 100), pic = (hud, r) => hud.img(`work_${r.s + 1}_${r.path}`), name = r => tx(WORKS[r.s][r.path].n);
export const halted = hud => !!hud.p.rise && !seat(hud.W, hud.p);
// Lohn der Aufgabe: Rest halbiert oder dauerhafter Zusatz je Weg
const prize = q => (q.rw ? t('qPerk' + q.path, Math.round([PERK.gather, PERK.tech, PERK.train][q.path] * 100)) : t('qHalf')), what = q => (q.k === 'mark' ? t('qMark', tx(BUILDINGS.mark.n), HOLD / 60) : q.k === 'got' ? t('qGot', q.m, tx(RN[q.r])) : t({ kill: 'qKill', chest: 'qChest', train: 'qTrain', up: 'qUp' }[q.k], q.m));
// Karte „Aufsteigen“ in der Haupthalle und beim Siedler
export function upCard(hud, on) {
  const { p, W } = hud, end = p.age >= LAST; if (p.rise) return { html: pic(hud, p.rise) + svg('age', 'over'), s: t('s_age'), n: t('riseNow', tx(AGES[p.rise.s + 1])), d: halted(hud) ? t('riseHalt') : t('riseLeft', mmss(left(W, p))), badge: pct(p.rise) + '%', act: 1, on };
  const c = end ? null : W.cost(p, 'w'), why = riseWhy(W, p); return { icon: 'age', n: t(end ? 'lastAge' : 'ageUp'), d: end ? '' : t('ageUpD', tx(AGES[p.age + 1])), cost: c, why: end ? 'max' : '', hot: c && !why && W.can(p, c), on };
}
// Seite mit den drei Vorteilen; läuft der Aufstieg schon, der Stand und „Abbrechen“
export function riseCards(hud, put) {
  const { a, p, W } = hud, r = p.rise; if (r) { put(0, { html: pic(hud, r), wn: tx(workDesc(r.s, r.path, p.f)), n: name(r), d: `${tx(PATHS[r.path])}: ${tx(workDesc(r.s, r.path, p.f))}`, d2: halted(hud) ? t('riseHalt') : t('riseLeft', mmss(left(W, p))), badge: pct(r) + '%', act: 1, on: () => { const h = seat(W, p); if (h) a.look(h.cx, h.cy); } }); put(1, { icon: 'cancel', n: t('riseStop'), d: t('riseStopD'), on: () => { a.cmd({ c: 'unrise' }); hud.dirty(); } }); return; }
  const c = W.cost(p, 'w'), why = riseWhy(W, p) || (W.can(p, c) ? '' : 'poor'); [0, 1, 2].forEach(i => { const w = WORKS[p.age][i]; put(i, { html: hud.img(`work_${p.age + 1}_${i}`), n: tx(w.n), wn: tx(workDesc(p.age, i, p.f)), d: `${tx(PATHS[i])}: ${tx(workDesc(p.age, i, p.f))}`, d2: hud.pick === i ? t('riseTap') : t('thenAge', tx(AGES[p.age + 1])), act: hud.pick === i, cost: c, time: STEP_TIME[p.age] / pace(W, p), why, on: () => { if (coarse() && hud.pick !== i) { hud.pick = i; hud.drawCards(); hud.tip(i, hud.el.card.children[i]); return; } hud.page = ''; hud.tip(-1); const q = a.cmd({ c: 'rise', w: i }); if (q && !q.ok) { hud.why(q.why); play('no'); } hud.dirty(); } }); });
}
// Anzeige des Zeitalters: Hinweis und Balken
export const ageTip = hud => { const { p, W } = hud, r = p.rise; return p.age >= LAST ? t('lastAge') : r ? `${t('riseNow', tx(AGES[r.s + 1]))} (${name(r)}). ${halted(hud) ? t('riseHalt') : t('riseLeft', mmss(left(W, p)))}` : t('ageUpD', tx(AGES[p.age + 1])); };
export const ageBar = hud => { const r = hud.p.rise; return r ? hud.bar(Math.round(r.w / r.W * 60), 60, '', halted(hud) ? 'lo' : 'go') : ''; };
export const riseProd = hud => { const r = hud.a.me >= 0 && hud.p.rise; return r ? `<button class="pd${halted(hud) ? ' stop' : ''}" data-a="ageup:0" aria-label="${esc(t('riseNow', tx(AGES[r.s + 1])))}" data-t="${esc(ageTip(hud))}">${pic(hud, r)}${hud.bar(Math.round(r.w / r.W * 40), 40, '', 'go')}</button>` : ''; };
// Aufgabe und Pause unter den Zielen (#task)
export function drawTask(hud) {
  const { p, W, a } = hud, q = p.task, E = hud.el.task ||= document.querySelector('#task'); let h = ''; if (hud.page !== 'work') hud.pick = -1; if (a.me >= 0 && p.alive) { if (halted(hud)) h += `<button class="chip warn" data-a="ageup:0" data-t="${esc(t('riseHalt'))}">${svg('pause')}<span>${t('riseHaltS')}</span></button>`;
    if (q && !q.ok && !q.off) { const at = q.x != null, n = q.k === 'mark' ? `${mmss(q.n)}/${mmss(q.m)}` : `${q.n}/${q.m}`, T = q.T ? `<i>${svg('clock')}${mmss((q.T - W.t) / HZ)}</i>` : ''; h += `<${at ? 'button' : 'div'} class="chip quest" ${at ? `data-a="at:${q.x},${q.y}"` : ''} data-t="${esc(`${what(q)}. ${prize(q)}. ${t(q.T ? 'qFreeT' : 'qFree')}${at ? ` ${t('qGo')}` : ''}`)}" style="--p:${Math.round(q.n / q.m * 100)}%">${svg(q.k === 'got' ? RES[q.r] : ICON[q.k])}<span>${esc(what(q))}</span><b>${n}</b>${T}</${at ? 'button' : 'div'}>`; } } hud.put('task', h);
}
export function riseEvents(hud) {
  const me = hud.a.me; for (const e of hud.W.ev) { if (e[1] !== me || me < 0) continue; if (e[0] === 'rise') { const q = hud.p.task; play('place'); hud.alert(t('riseGo', tx(WORKS[e[2]][e[3]].n)), { i: 'age', c: 'ok' }); if (q && !q.ok && !q.off) hud.alert(`${t('qNew')}: ${what(q)}. ${prize(q)}`, { i: q.k === 'got' ? RES[q.r] : ICON[q.k], c: 'gold', x: q.x, y: q.y, ping: q.x == null ? 0 : undefined, ms: 11000 }); hud.dirty(); } else if (e[0] === 'unrise') { hud.toast(t('riseOff')); hud.dirty(); }
    else if (e[0] === 'task') { if (e[2] > 0) { play('free'); hud.alert(`${t('qDone')}: ${prize({ rw: e[3], path: e[4] })}`, { i: 'star', c: 'gold', ms: 9000 }); } else hud.alert(t('qGone'), { i: 'clock', ms: 5000 }); } }
  const s = halted(hud) && me >= 0 && hud.p.alive; if (s && !hud.stuck) hud.alert(t('riseHalt'), { i: 'pause', c: 'bad' }); hud.stuck = s;
}
