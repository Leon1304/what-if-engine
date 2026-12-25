// Knöpfe, Zielwahl, Meldungen und Klänge für die Söldner mit Fähigkeit (Regeln in mercs.js, Bild in mercfx.js). Texte und Symbole stehen hier dabei, damit lang.js und icons.js unberührt bleiben
import { COLORS } from './data.js'; import { SKILL, isSkilled, preyAt, blastable, ready } from './mercs.js'; import { svg, addIcons } from './icons.js'; import { L, t, tx } from './lang.js'; import { play } from './audio.js';
const HZ = 10, coarse = () => matchMedia('(pointer:coarse)').matches, secs = (W, T) => Math.max(0, Math.ceil(((T || 0) - W.t) / HZ));
Object.assign(L, {
  mercWell: ['Hier ist niemand verwundet', 'Nobody is wounded here'], mercNone: ['Kein Feind in der Nähe, den die Hunde wittern', 'No foe nearby for the hounds to scent'], mercBld: ['Wähle ein feindliches Gebäude, das du schon gesehen hast', 'Choose an enemy building you have already seen'],
  mercAimB: ['{0}: Feindliches Gebäude anklicken, Rechtsklick bricht ab', '{0}: click an enemy building, right-click cancels'], mercAimBT: ['{0}: Feindliches Gebäude antippen', '{0}: tap an enemy building'],
  mercPage: ['Fähigkeiten der Söldner', 'Mercenary abilities'], mercPageD: ['Zeigt, was die ausgewählten Söldner können', 'Shows what the chosen mercenaries can do'], mercReady: ['{0} von {1} bereit', '{0} of {1} ready'], mercWait: ['{0}: bereit in {1} s', '{0}: ready in {1} s'], mercNow: ['{0}: bereit', '{0}: ready'],
  mercFuse: ['Lunte brennt an: {0}. Schick Siedler hin', 'A fuse is burning at: {0}. Send settlers'], mercOut: ['Sprengladung entschärft', 'Charge defused'], mercOut0: ['Deine Sprengladung wurde entschärft', 'Your charge was defused'], mercGold: ['Kopfgeld kassiert: {0} Gold', 'Bounty collected: {0} gold'], mercMark: ['Auf einen deiner Leute ist ein Kopfgeld ausgesetzt', 'There is a bounty on one of your men'],
});
addIcons({
  wall_: '<path d="M2 5l6-2v14l-3 3-3-3z" fill="#4a7fd0"/><path d="M16 3l6 2v12l-3 3-3-3z" fill="#4a7fd0"/><path d="M7 4l5-2 5 2v13l-5 5-5-5z" fill="#e8dcc0"/><path d="M12 2l5 2v13l-5 5z" fill="#c3b48e"/><circle cx="12" cy="11" r="2.600" fill="#8c96a0"/><path d="M7 11h2.500M14.500 11H17" stroke="#6d757e" stroke-width="1.600"/>',
  falcon: '<path d="M12 9C9 4 5 3 1 4c1 5 5 8 9 9l-1 6 3 3 3-3-1-6c4-1 8-4 9-9-4-1-8 0-11 5z" fill="#8a6a4c"/><path d="M12 9c3-5 7-6 11-5-1 5-5 8-9 9l1 6-3 3z" fill="#5f4633"/><path d="M10 13l2 2 2-2 .700 5L12 20l-2.700-2z" fill="#efe2c6"/><circle cx="12" cy="8" r="2.700" fill="#3f2f22"/><path d="M11 9.500h2l-1 2.200z" fill="#f2b93a"/>',
  net_: '<path d="M4 9l8-6 8 6-2 10H6z" fill="#cdb98a" fill-opacity=".22"/><path d="M4 9l8-6 8 6-2 10H6zM12 3v16M8 6l2 13M16 6l-2 13M4.500 11.500h15M5.200 15.500h13.600" stroke="#e8d6a4" stroke-width="1.300" fill="none"/><g fill="#8c96a0"><circle cx="6" cy="20" r="1.800"/><circle cx="10" cy="20.600" r="1.800"/><circle cx="14" cy="20.600" r="1.800"/><circle cx="18" cy="20" r="1.800"/></g>',
  bandage: '<g transform="rotate(-38 12 12)"><rect x="1.500" y="7.500" width="21" height="9" rx="4.500" fill="#f4ead2"/><rect x="8" y="7.500" width="8" height="9" fill="#e0cfa4"/><path d="M12 9v6M9 12h6" stroke="#d8402e" stroke-width="2.200"/></g><circle cx="4.500" cy="5" r="1.500" fill="#8ff0a0"/><circle cx="20" cy="19.500" r="1.500" fill="#8ff0a0"/>',
  hound: '<path d="M3 5l5 1 5-2 4 4 5 2-1 4-6 2-2 6H5l1-8z" fill="#a87442"/><path d="M3 5l5 1-1 8-3 1-2-5z" fill="#4a3424"/><path d="M13 4l4 4 5 2-1 2-7-1z" fill="#c08c58"/><circle cx="14" cy="8.800" r="1.200" fill="#1a120c"/><circle cx="21.300" cy="10.600" r="1.300" fill="#1a120c"/><path d="M15.500 15l1.500 2 1.200-2.800" fill="#fff"/><path d="M5.500 18h8" stroke="#d8402e" stroke-width="2.200"/>',
  charge_: '<path d="M4 9h12v11a6 2.500 0 0 1-12 0z" fill="#8a5230"/><ellipse cx="10" cy="9" rx="6" ry="2.300" fill="#b9824e"/><path d="M4 13q6 3 12 0M4 18q6 3 12 0" stroke="#8c96a0" stroke-width="1.700" fill="none"/><path d="M10 9c0-5 5-1 6-4.500" stroke="#e8d6a4" stroke-width="1.500" fill="none"/><path d="M17.500 0l1 2.700 2.700-.700-1.300 2.500 2.500 1.500-2.800.500.300 2.800-2.100-2-2 1.700.500-2.800-2.700-.700 2.500-1.300z" fill="#ffc34a"/>',
  smoke_: '<circle cx="8" cy="8" r="5" fill="#b9bdc0"/><circle cx="15" cy="7" r="5.500" fill="#d6d9da"/><circle cx="18.500" cy="12" r="4" fill="#a7abae"/><circle cx="11" cy="11.500" r="4.500" fill="#eceeee"/><path d="M6 17h12l-2 5H8z" fill="#a8623c"/><path d="M5 15h14v2.500H5z" fill="#c98154"/>',
  wanted: '<path d="M4 1.500l16 1-.500 20L4.500 22z" fill="#eadbb4"/><path d="M6.500 4.500h11v2.200h-11z" fill="#8a2a1a"/><path d="M8 9h8v7H8z" fill="#c8a878"/><circle cx="12" cy="11.500" r="2" fill="#4a3424"/><path d="M8.700 16c.500-3 6.100-3 6.600 0z" fill="#4a3424"/><path d="M7 18.500h10M8.500 20.300h7" stroke="#6a5238" stroke-width="1.200"/><circle cx="17.500" cy="19" r="2" fill="#d8402e"/>',
});

// ---------- Befehlsfeld ----------
const kinds = S => { const M = new Map(); for (const u of S) if (isSkilled(u.t)) { if (!M.has(u.t)) M.set(u.t, []); M.get(u.t).push(u); } return M; };
// Eine Karte je Art der ausgewählten Söldner. Ist nicht genug Platz (Held, viele Arten), kommt ein Knopf zu einer eigenen Seite
export function mercCards(H, o) {
  const { a, W, p } = H; if (a.me < 0 || !p?.alive || W.over) return o; const M = H.page && H.page !== 'merc' ? null : kinds(a.units()); if (!M?.size) { if (H.page === 'merc') H.page = ''; return o; } const own = H.page === 'merc';
  const card = ([k, L]) => { const A = SKILL[k], n = tx(A.n), R = L.filter(u => ready(W, u)).length, s = R ? 0 : Math.min(...L.map(u => secs(W, u.acd))); return { html: svg(A.icon) + (s ? `<i class="cool" style="--p:${Math.round(s / A.cd * 100)}%"></i><u>${s}</u>` : ''), n, d: `${tx(A.d)}. ${t('heroCdD', A.cd)}${L.length > 1 ? `. ${t('mercReady', R, L.length)}` : ''}`, badge: L.length > 1 && R ? R : '', why: R ? '' : 'heroCd', act: a.inp.mode?.c === 'm_' + k, on: () => (A.aim ? aim(H, k) : a.cmd({ c: 'merc', k, u: L.map(u => u.id) })) }; };
  if (own) { const q = Array(15).fill(null); [...M].forEach((m, i) => { q[i] = card(m); }); q[14] = { icon: 'back', n: t('backK'), on: () => { H.page = ''; H.dirty(); } }; return q; }
  const free = [2, 3, 4, 8, 12, 1].filter(i => !o[i]); if (M.size <= free.length) [...M].forEach((m, i) => { o[free[i]] = card(m); }); else if (free.length || o[8]) o[free[0] ?? 8] = { icon: 'wanted', n: t('mercPage'), d: t('mercPageD'), badge: M.size, on: () => { H.page = 'merc'; H.dirty(); } }; return o;
}
function aim(H, k) {
  const a = H.a, A = SKILL[k], n = tx(A.n), T = coarse(); a.inp.aimFor('m_' + k); H.hint(A.aim === 'b' ? t(T ? 'mercAimBT' : 'mercAimB', n) : t(T ? 'heroAimT' : 'heroAimH', n));
  a.view.mercAim = () => { const L = a.inp.mode?.c === 'm_' + k && a.s ? a.units().filter(u => u.t === k && ready(a.s.W, u)) : []; if (!L.length) { a.view.mercAim = null; return null; } const m = a.inp.m; return { L, k, g: m?.in ? a.view.ground(m.x, m.y) : null, m }; };
}
// Zielklick aus input.js target(): true = war eine Fähigkeit. Das Netz und der Steckbrief suchen sich den nächsten Feind am Klick, die Ladung das Gebäude unter dem Zeiger
export function mercTarget(I, c, x, y, q) {
  if (!c?.startsWith?.('m_')) return false; const a = I.a, W = a.s.W, k = c.slice(2), A = SKILL[k], g = a.view.ground(x, y), S = a.units().filter(u => u.t === k), no = w => { a.hud.why(w); play('no'); return true; }; if (!S.length) { I.cancel(); return true; }
  const e = a.view.pick(x, y, 1.4), m = { c: 'merc', k, u: S.map(u => u.id), x: g[0], y: g[1], q };
  if (A.aim === 'b') { if (!blastable(W, a.me, e)) return no('mercBld'); m.b = e.id; m.x = e.cx; m.y = e.cy; } else if (A.aim === 'u') { const f = e?.k === 'u' && W.foe(a.me, e.p) && !e.ttl ? e : preyAt(W, a.me, ...g); if (!f) return no('heroAim'); m.b = f.id; m.x = f.x; m.y = f.y; } else if (k === 'netz' && e?.k === 'u' && W.foe(a.me, e.p)) { m.x = e.x; m.y = e.y; } else if (k !== 'falc' && !W.vis[a.me][W.pf.cell(...g)]) return no('dark');
  a.cmd(m); I.flag([m.x, m.y], 0xff9a3c); a.hud.voice('war'); if (!q) I.cancel(); return true;
}
// Auswahlfeld eines einzelnen Söldners: Fähigkeit und wann sie wieder geht
export function mercInfo(H, u) { if (!isSkilled(u.t) || u.p !== H.a.me) return ''; const s = secs(H.W, u.acd), n = tx(SKILL[u.t].n); return `<p class="${s ? 'dim' : 'good'}">${s ? t('mercWait', n, s) : t('mercNow', n)}</p>`; }

// ---------- Meldungen und Klänge, alles aus dem vorhandenen Bestand ----------
const SND = { shwall: ['shield', 1], falc: ['arrow', .9], netz: ['net', 1], medic: ['up', .7], houndm: ['wolf', .8], sabot: ['place', .8], rauch: ['gren', .5], bounty: ['mark', .7] };
export function mercNews(H) {
  const { W, a } = H, me = a.me, E = a.ears; for (const e of W.ev) switch (e[0]) {
    case 'merc': { const [, p, , k, x, y, X, Y, id] = e, [n, g] = SND[k], v = k === 'medic' || k === 'bounty' ? 0 : E.at(n, x, y, g); if (p === me) { if (!v && (k === 'medic' || k === 'bounty')) play(n, g); H.dirty(); } if (k === 'shwall' && v > .1) { E.at('horn', x, y, .55); E.cry('yell', x, y, { v: 1 }); } else if (k === 'houndm') E.at('growl', x, y, .9); else if (k === 'netz') E.at('fling', x, y, .4); else if (k === 'rauch') E.at('douse', X, Y, .8);
      const b = id ? W.id.get(id) : null; if (b && p !== me && b.p === me) { if (k === 'sabot') { H.alert(t('mercFuse', H.bName(b)), { i: 'charge_', c: 'bad', x: b.cx, y: b.cy, col: COLORS[W.P[p]?.color] }); play('warn'); } else if (k === 'bounty') H.alert(t('mercMark'), { i: 'wanted', c: 'bad', x: b.x, y: b.y, col: COLORS[W.P[p]?.color] }); } break; }
    case 'bounty': if (e[1] === me) { H.toast(t('mercGold', e[4])); play('coin'); } break;
    case 'defuse': { E.at('douse', e[1], e[2], 1); const b = W.id.get(e[3]); if (b?.p === me) H.toast(t('mercOut')); else if (e[4] === me) H.toast(t('mercOut0'), 'bad'); break; }
    case 'whistle': E.at('growl', e[1], e[2], .3); break;
  }
}
