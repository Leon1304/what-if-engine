// Laptop-Reiter „Pinnwand“ (Hallen-Ereignisse): Wettervorhersage, laufende Vorfälle mit Knöpfen (Dachdecker, Gummihühner behalten/zurück,
// Starthilfe, Neonröhre), letzter Prüfbericht, Lagerkatze, Vorfall-Logbuch, Erfolge. Eingehängt über ui.extTabs / ui.extActs (kleine Ergänzung in ui.js).
// Koop-Gast: Knöpfe gehen per RPC an den Host (coopsync: evAct).
import { hx } from './ev_common.js';
import { hourAt } from './data.js';
import { ACH } from './achievements.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const hhmm = t => { const h = hourAt(t), H = Math.floor(h), M = Math.floor((h - H) * 60 / 5) * 5; return String(H).padStart(2, '0') + ':' + String(M).padStart(2, '0'); };
const CSS = `
.tab-board .eb-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.tab-board .eb-box{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:10px 12px}
.tab-board .eb-box h5{margin:0 0 8px}
.tab-board .eb-fc{display:flex;gap:8px;flex-wrap:wrap}
.tab-board .eb-fc div{flex:1 1 90px;background:rgba(0,0,0,.25);border-radius:8px;padding:8px;text-align:center}
.tab-board .eb-fc b{display:block;font-size:22px}
.tab-board .eb-fc .now{outline:2px solid #ffd34d}
.tab-board .eb-inc{display:flex;align-items:center;gap:10px;padding:7px 0;border-top:1px solid rgba(255,255,255,.06)}
.tab-board .eb-inc:first-of-type{border-top:0}
.tab-board .eb-inc span{flex:1}
.tab-board .eb-inc small{display:block;opacity:.7}
.tab-board .eb-log li{list-style:none;padding:3px 0;border-top:1px solid rgba(255,255,255,.05)}
.tab-board .eb-log{margin:0;padding:0;max-height:180px;overflow:auto}
.tab-board .eb-log em{opacity:.6;font-style:normal;margin-right:6px}
.tab-board .eb-ach{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px}
.tab-board .eb-ach div{background:rgba(0,0,0,.22);border-radius:8px;padding:7px 9px;opacity:.55}
.tab-board .eb-ach div.on{opacity:1;background:rgba(255,211,77,.13);outline:1px solid rgba(255,211,77,.45)}
.tab-board .eb-ach b{display:block}
.tab-board .eb-ach small{display:block;opacity:.75}
.tab-board .eb-bar{height:4px;background:rgba(255,255,255,.1);border-radius:2px;margin-top:5px}
.tab-board .eb-bar i{display:block;height:100%;background:#ffd34d;border-radius:2px}
.tab-board .eb-wide{grid-column:1/-1}
`;

export class EvBoard {
  constructor() { this.name = 'evboard'; }
  init(app) {
    this.app = app;
    if (!document.getElementById('ev-board-css')) { const s = document.createElement('style'); s.id = 'ev-board-css'; s.textContent = CSS; document.head.appendChild(s); }
    // Aktionen (Host führt aus; Gast über RPC)
    app.evAct = (n, x) => {
      const A = { roofer: () => app.evHall?.callRoofer(), tube: () => app.evHall?.replaceTube(), wrongKeep: () => app.evTruck?.wrongKeep(), wrongReturn: () => app.evTruck?.wrongReturn(), jump: () => app.evTruck?.jumpStart() };
      return A[n] ? A[n](x) || { ok: false } : { ok: false, err: 'x' };
    };
    const ui = app.ui; if (!ui) return;
    (ui.extTabs ||= []).push({ id: 'board', icon: 'pin', live: true, render: () => this.render(), badge: () => { const n = this.incidents().filter(i => i.act).length; return n ? `<sup class="hot">${n}</sup>` : ''; } });
    (ui.extActs ||= {}).evAct = async ds => {
      const r = app.coop?.guest ? await app.coop.sync.call('evAct', [ds.n]) : app.evAct(ds.n);
      if (r && !r.ok && r.err === 'money') ui.toast(app.t('err.money'), 'bad');
    };
  }
  get H() { return hx(this.app); }
  // laufende Vorfälle: [{ ic, t, sub, act: [[aktion, text]] }]
  incidents() {
    const app = this.app, t = app.t, H = this.H; if (!H) return [];
    const out = [], now = app.eco.S.time;
    if (H.power?.out) out.push({ ic: 'bolt', t: t('ev.b.power'), sub: t('ev.b.powerSub') });
    if (H.leak?.on) out.push({ ic: 'drop', t: t('ev.b.leak'), sub: H.leak.fixAt ? t('ev.b.leakComing', { n: Math.max(0, Math.round(H.leak.fixAt - now)) }) : t('ev.b.leakSub'), act: H.leak.fixAt ? null : [['roofer', t('ev.b.roofer', { n: 450 })]] });
    if (H.wrong?.st === 'here') out.push({ ic: 'crate', t: t('ev.b.wrong'), sub: t('ev.b.wrongSub', { n: Math.round((H.wrong.orig?.total || 0) * .6) }), act: [['wrongKeep', t('ev.b.keep')], ['wrongReturn', t('ev.b.return')]] });
    const X = app.evTruck?.stuckInfo?.(); if (X) out.push({ ic: 'truck', t: t('ev.b.stuck.' + X.kind), sub: t(X.jump ? 'ev.b.jumpComing' : 'ev.b.stuckSub'), act: X.jump ? null : [['jump', t('ev.b.jump', { n: 200 })]] });
    if (H.lost && !H.lost.done) out.push({ ic: 'map', t: t('ev.b.lost'), sub: t('ev.b.lostSub', { n: Math.max(0, Math.round(H.lost.at - now)) }) });
    if (H.pig) out.push({ ic: 'warn', t: t('ev.b.pig', { n: H.pig.birds.filter(b => !b.t1).length }), sub: t(app.eco.has('pnet') ? 'ev.b.pigNet' : 'ev.b.pigSub') });
    if (H.cat?.st === 'visit') out.push({ ic: 'star', t: t('ev.b.cat'), sub: t('ev.b.catSub') });
    if (H.insp) out.push({ ic: 'idcard', t: t('ev.b.insp'), sub: t('ev.b.inspSub') });
    if (!app.evHall?.tubeOk?.()) out.push({ ic: 'bolt', t: t('ev.b.tube'), sub: t('ev.b.tubeSub'), act: [['tube', t('ev.b.tubeBtn', { n: 60 })]] });
    return out;
  }
  render() {
    const app = this.app, t = app.t, H = this.H || { log: [], ach: {}, st: {} }, now = app.eco.S.time;
    // Wetter
    const fc = (app.evWeather?.forecast?.() || []).slice(0, 4).map(x => `<div class="${x.now ? 'now' : ''}"><b>${esc(t('ev.fc.ic.' + x.k))}</b>${esc(t('ev.fc.' + x.k))}<small>${esc(x.now ? t('ev.fc.now') : t('ev.fc.at', { h: hhmm(x.at), n: Math.max(1, Math.round((x.at - now) / 60)) }))}</small></div>`).join('');
    // Vorfälle
    const inc = this.incidents().map(i => `<div class="eb-inc"><span><b>${esc(i.t)}</b><small>${esc(i.sub || '')}</small></span>${(i.act || []).map(([a, txt]) => `<button class="btn hz sm" data-act="evAct" data-n="${a}">${esc(txt)}</button>`).join('')}</div>`).join('') || `<div class="empty sm">${esc(t('ev.b.calm'))}</div>`;
    // Prüfbericht
    const L = H.inspLast; const rep = L ? `<p>${esc(t(L.defects.length ? 'ev.b.repBad' : 'ev.b.repOk', { n: Math.abs(L.money) }))}</p>${L.defects.length ? `<ul class="eb-log">${L.defects.map(k => `<li>✗ ${esc(t('why.ev.insp_' + k))}</li>`).join('')}</ul>` : ''}` : `<div class="empty sm">${esc(t('ev.b.noRep'))}</div>`;
    // Katze
    const C = H.cat; const cat = C?.st === 'adopted' ? `<p><b>${esc(C.name)}</b> · ${esc(t('ev.b.catAge', { n: Math.max(1, Math.round((now - (C.since || 0)) / 1200)) }))}</p><small>${esc(t('ev.b.catTip'))}</small>` : `<div class="empty sm">${esc(t('ev.b.noCat'))}</div>`;
    // Logbuch
    const log = (H.log || []).map(e => `<li><em>${esc(hhmm(e.t))}</em>${esc(t(e.k, { ...e.v, list: (e.v?.list || []).map(k => t('why.ev.insp_' + k)).join(', ') }))}</li>`).join('') || `<li>${esc(t('ev.b.noLog'))}</li>`;
    // Erfolge
    const have = Object.keys(H.ach || {}).length;
    const ach = ACH.map(([id, k, n, xp]) => { const v = Math.min(n, H.st?.[k] || 0), on = H.ach?.[id] != null; return `<div class="${on ? 'on' : ''}"><b>${on ? '★ ' : ''}${esc(t('ach.' + id))}</b><small>${esc(t('achd.' + id, { n }))} · ${xp} XP</small>${on ? '' : `<div class="eb-bar"><i style="width:${Math.round(v / n * 100)}%"></i></div>`}</div>`; }).join('');
    return `<div class="eb-grid">
      <div class="eb-box"><h5>${esc(t('ev.b.weather'))}</h5><div class="eb-fc">${fc}</div></div>
      <div class="eb-box"><h5>${esc(t('ev.b.inc'))}</h5>${inc}</div>
      <div class="eb-box"><h5>${esc(t('ev.b.rep'))}</h5>${rep}</div>
      <div class="eb-box"><h5>${esc(t('ev.b.catT'))}</h5>${cat}</div>
      <div class="eb-box eb-wide"><h5>${esc(t('ev.b.log'))}</h5><ul class="eb-log">${log}</ul></div>
      <div class="eb-box eb-wide"><h5>${esc(t('ev.b.ach', { n: have, m: ACH.length }))}</h5><div class="eb-ach">${ach}</div></div>
    </div>`;
  }
}
