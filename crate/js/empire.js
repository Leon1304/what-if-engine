// Imperium, Macht & Schutz, Luxus-Käufe (Leon 04.12.2026: „irgendwas muss man sich mit dem Geld kaufen können“ → Imperium, Luxus, Macht & Schutz).
// Laptop-Reiter „Imperium“ (Stadtkarte des Hafenviertels):
//   Geschäfte (data.js EMP_PROPS) kaufen → Einnahmen je Spieltag + Vorteil (eco.perk → economy._pk) · Ausbau 1–3 (+40 % je Stufe) · Schutz 0–3 (Wachleute vor Ort)
//   Rivalen (Don Waschbär, EMP_RIVAL): Angriff auf ein Geschäft mit 120 s Vorwarnung → Schutzgeld zahlen, Wachtrupp schicken oder Glück haben;
//     verloren → beschädigt (keine Einnahmen/Vorteile) bis zur Reparatur
//   Kontakte (EMP_CONTACTS): Hafenmeister, Polizeichef, Richter, Bürgermeister – Abo je Spieltag, zu Tagesbeginn abgebucht
//   Sicherheitsdienst (EMP_GUARDS, braucht Ausbau „Wachhaus“): Wachleute senken die Einbruchchance (burglars.chance) und kämpfen mit (guards.js)
//   Luxus: Autos (LUX_CARS, Garage „garage3“), vergoldete Sammlerwaffen (LUX_TROPHIES, Lounge), Spielautomat (SLOT, Lounge)
// Zustand eco.S.emp (Spielstand + Koop-Spiegel): own {id: {lvl, prot, dmg, since}}, cont {id: 1}, day, guards, att {id, at, until, squad} | null,
//   nextAtt, acc, cars {id: 1}, troph {id: 1}, log [{t, k, id, n}], stats {inc, won, lost, paid, slotIn, slotOut}
// Aktionen beim Host: app.empAct(n, id, v) → {ok, err?, …}; Gast per RPC 'empAct' (coopsync.js).
import { EMP_DAY, EMP_PROPS, EMP_PROP_IDS, EMP_UP, EMP_PROT, EMP_RIVAL, EMP_CONTACTS, EMP_CONTACT_IDS, EMP_GUARDS, LUX_CARS, LUX_CAR_IDS,
  LUX_TROPHIES, LUX_TROPHY_IDS, SLOT, WEAPONS, dayAt } from './data.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const money = n => '$' + Math.round(n).toLocaleString('en-US');
export const EMP0 = () => ({ own: {}, cont: {}, day: null, guards: 0, att: null, nextAtt: null, acc: 0, cars: {}, troph: {}, log: [], stats: { inc: 0, won: 0, lost: 0, paid: 0, slotIn: 0, slotOut: 0 } });
const CSS = `
.tab-empire .em-top{display:flex;gap:10px;margin:0 0 12px;flex-wrap:wrap}
.tab-empire .em-kpi{flex:1;min-width:130px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:8px 12px}
.tab-empire .em-kpi small{display:block;opacity:.65;font-size:11px;letter-spacing:.06em;text-transform:uppercase}
.tab-empire .em-kpi b{font-size:20px}
.tab-empire .em-kpi.warn{border-color:rgba(255,90,70,.7);background:rgba(255,90,70,.12)}
.tab-empire .em-main{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:12px}
.tab-empire .em-map{position:relative;border-radius:12px;overflow:hidden;border:1px solid rgba(255,255,255,.1);background:#141c22}
.tab-empire .em-map svg{display:block;width:100%;height:auto}
.tab-empire .em-map .blk{fill:#26313a;stroke:#33414c;stroke-width:.3}
.tab-empire .em-map .blk.d-dock{fill:#2a3238}.tab-empire .em-map .blk.d-center{fill:#2d2f3c}.tab-empire .em-map .blk.d-old{fill:#332b28}.tab-empire .em-map .blk.d-ind{fill:#2b302a}
.tab-empire .em-map .water{fill:#0f2a36}.tab-empire .em-map .pier{fill:#3a434a}
.tab-empire .em-map .road{stroke:#59636b;stroke-width:1.6;fill:none}.tab-empire .em-map .road.s{stroke-width:.8;stroke:#454f57}
.tab-empire .em-map .lbl{fill:#9fb0bb;font:600 3px sans-serif;letter-spacing:.3px;text-transform:uppercase;opacity:.75}
.tab-empire .em-map .pin{cursor:pointer}
.tab-empire .em-map .pin circle{stroke:#0b0f12;stroke-width:.6}
.tab-empire .em-map .pin.own circle{fill:#ffd34d}.tab-empire .em-map .pin.free circle{fill:#9ad1ff}.tab-empire .em-map .pin.lock circle{fill:#5d666d}
.tab-empire .em-map .pin.dmg circle{fill:#ff6a4d}.tab-empire .em-map .pin.att circle{fill:#ff3b30;animation:emPulse 1s infinite}
.tab-empire .em-map .pin.sel circle{stroke:#fff;stroke-width:1}
.tab-empire .em-map .pin text{fill:#e9eef2;font:700 2.6px sans-serif;text-anchor:middle;pointer-events:none}
.tab-empire .em-map .home rect{fill:#e7b21e}
@keyframes emPulse{50%{opacity:.35}}
.tab-empire .em-side{display:flex;flex-direction:column;gap:10px}
.tab-empire .em-card{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:10px 12px}
.tab-empire .em-card h4{margin:0 0 6px;display:flex;justify-content:space-between;align-items:baseline;gap:8px}
.tab-empire .em-card h4 small{opacity:.65;font-weight:400}
.tab-empire .em-card p{margin:0 0 8px;opacity:.85;font-size:13px}
.tab-empire .em-row{display:flex;align-items:center;gap:8px;margin:5px 0;flex-wrap:wrap}
.tab-empire .em-row>span{flex:1;min-width:120px;font-size:13px}
.tab-empire .em-row>span small{display:block;opacity:.65;font-size:11px}
.tab-empire .em-att{border-color:rgba(255,59,48,.8);background:rgba(255,59,48,.14)}
.tab-empire .em-pips{display:inline-flex;gap:3px;vertical-align:middle}.tab-empire .em-pips i{width:9px;height:9px;border-radius:2px;background:rgba(255,255,255,.15)}.tab-empire .em-pips i.on{background:#ffd34d}
.tab-empire .em-sec{margin:14px 0 6px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.7}
.tab-empire .em-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:8px}
.tab-empire .em-log{font-size:12px;opacity:.8;margin:0;padding-left:16px}
.tab-empire .em-tag{display:inline-block;font-size:10px;padding:1px 6px;border-radius:5px;background:rgba(255,211,77,.18);color:#ffd34d;margin-left:6px}
.tab-empire .em-tag.bad{background:rgba(255,90,70,.2);color:#ff8a70}
`;

export class Empire {
  constructor() { this.name = 'empire'; this.sel = null; this.lt = 0; }
  init(app) {
    this.app = app; app.empire = this;
    if (!document.getElementById('empire-css')) { const s = document.createElement('style'); s.id = 'empire-css'; s.textContent = CSS; document.head.appendChild(s); }
    app.empAct = (n, id, v) => this.act(n, id, v);
    this._pf = n => this.perk(n); this._hook();
    const ui = app.ui; if (!ui) return;
    (ui.extTabs ||= []).push({ id: 'empire', icon: 'crown', live: true, render: () => this.render(),
      badge: () => this.S?.att ? '<sup class="hot">!</sup>' : '' });
    (ui.extActs ||= {}).empire = async ds => this.uiAct(ds);
  }
  // Zustand (immer gültig, auch bei alten Spielständen)
  get S() {
    const E = this.app.eco?.S; if (!E) return null;
    if (!E.emp || typeof E.emp !== 'object') E.emp = EMP0();
    const d = EMP0(), S = E.emp;
    for (const k of Object.keys(d)) if (S[k] === undefined) S[k] = d[k];
    return S;
  }
  get t() { return this.app.t; }
  now() { return this.app.eco?.S.time ?? 0; }
  lvl() { return this.app.eco?.level() ?? 1; }
  host() { return !this.app.coop?.guest; }

  // ---------- Werte ----------
  incOf(id) { const P = EMP_PROPS[id], o = this.S?.own[id]; if (!P || !o || o.dmg) return 0; return P.inc * (1 + EMP_UP.inc * (o.lvl | 0)); }
  incDay() { return EMP_PROP_IDS.reduce((s, id) => s + this.incOf(id), 0); }
  costDay() { const S = this.S; if (!S) return 0; return EMP_CONTACT_IDS.reduce((s, id) => s + (S.cont[id] ? EMP_CONTACTS[id].day : 0), 0) + (S.guards | 0) * EMP_GUARDS.day; }
  worth() { const S = this.S; if (!S) return 0; return EMP_PROP_IDS.reduce((s, id) => { const o = S.own[id]; if (!o) return s; const P = EMP_PROPS[id]; return s + P.cost * (1 + EMP_UP.cost.slice(0, o.lvl | 0).reduce((a, b) => a + b, 0)); }, 0); }
  perk(name) {
    const S = this.S; if (!S) return 1; let f = 1;
    for (const id of EMP_PROP_IDS) { const o = S.own[id], pk = EMP_PROPS[id].perk; if (o && !o.dmg && pk && pk[name] != null) f *= pk[name]; }
    for (const id of EMP_CONTACT_IDS) { const pk = EMP_CONTACTS[id].perk; if (S.cont[id] && pk[name] != null) f *= pk[name]; }
    return f;
  }
  // Wachleute senken die Einbruchchance (burglars.js fragt guardF())
  guardF() { return EMP_GUARDS.burgP[Math.min(EMP_GUARDS.max, this.S?.guards | 0)] ?? 1; }
  _log(k, id, n) { const S = this.S; S.log.unshift({ t: this.now(), k, id, n: n ?? null }); S.log.length = Math.min(S.log.length, 8); }

  // Vorteile an die Wirtschaft hängen (eco wird bei Neues Spiel/Laden ersetzt → jedes Bild prüfen)
  _hook() { const e = this.app.eco; if (e && e.perk !== this._pf) e.perk = this._pf; }
  refresh() { this._hook(); }
  // ---------- Ablauf (nur Host) ----------
  update(dt) {
    this._hook();
    const app = this.app, eco = app.eco, S = this.S; if (!S || !eco || !this.host() || app.paused) return;
    const now = this.now();
    // Einnahmen laufend, gebucht alle 30 s Spielzeit
    const inc = this.incDay(); S.acc += inc * dt / EMP_DAY;
    if (S.acc >= 1 && ((this._bookT = (this._bookT || 0) + dt) >= 30 || S.acc > 5000)) { const n = Math.floor(S.acc); S.acc -= n; this._bookT = 0; eco.earn(n, 'empire'); S.stats.inc += n; }
    // Tageswechsel: Kontakte + Wachleute bezahlen
    const day = dayAt(now);
    if (S.day == null) S.day = day;
    else if (day !== S.day) { S.day = day; this._payDay(); }
    // Rivalen
    this._rivals(now);
  }
  _payDay() {
    const app = this.app, eco = app.eco, S = this.S, t = this.t;
    for (const id of EMP_CONTACT_IDS) if (S.cont[id]) {
      if (eco.spend(EMP_CONTACTS[id].day, 'contact')) continue;
      delete S.cont[id]; this._log('contLost', id); app.ui?.toast(t('emp.toast.contLost', { name: t('emp.c.' + id) }), 'bad');
    }
    if (S.guards > 0) {
      const c = S.guards * EMP_GUARDS.day;
      if (!eco.spend(c, 'guards')) { S.guards = 0; this._log('guardsLost'); app.ui?.toast(t('emp.toast.guardsLost'), 'bad'); app.events?.('guardsChanged', { n: 0 }); }
    }
  }
  _rivals(now) {
    const app = this.app, eco = app.eco, S = this.S, t = this.t;
    const owned = EMP_PROP_IDS.filter(id => S.own[id] && !S.own[id].dmg);
    const ok = owned.length >= EMP_RIVAL.minProps || (owned.length >= 1 && this.lvl() >= EMP_RIVAL.minLvl);
    if (!S.att) {
      if (!ok) { S.nextAtt = null; return; }
      if (S.nextAtt == null) { S.nextAtt = now + EMP_RIVAL.every[0] + eco.rand() * (EMP_RIVAL.every[1] - EMP_RIVAL.every[0]); return; }
      if (now < S.nextAtt) return;
      const id = owned[Math.floor(eco.rand() * owned.length)];
      S.att = { id, at: now, until: now + EMP_RIVAL.warn, squad: false }; S.nextAtt = null;
      this._log('att', id);
      app.ui?.toast(t('emp.toast.att', { name: t('emp.p.' + id), n: EMP_RIVAL.warn }), 'bad'); app.audio?.play('deny');
      app.events?.('empireAttack', { id });
      return;
    }
    if (now < S.att.until) return;
    // Entscheidung
    const A0 = S.att, o = S.own[A0.id]; S.att = null;
    if (!o) return;
    const p = EMP_PROT.lose[Math.min(EMP_PROT.max, o.prot | 0)] * (A0.squad ? EMP_RIVAL.squadF : 1);
    if (eco.rand() < p) {
      o.dmg = true; S.stats.lost++; this._log('lost', A0.id);
      app.ui?.toast(t('emp.toast.lost', { name: t('emp.p.' + A0.id) }), 'bad'); app.events?.('empireLost', { id: A0.id });
    } else {
      S.stats.won++; this._log('won', A0.id); app.ui?.toast(t('emp.toast.won', { name: t('emp.p.' + A0.id) }), 'good');
      for (const e of eco.gainXp(EMP_RIVAL.xp)) app.events?.(e.type, e);
      app.events?.('empireWon', { id: A0.id });
    }
  }

  // ---------- Aktionen (Host; Gast per RPC) ----------
  act(n, id, v) {
    const app = this.app, eco = app.eco, S = this.S, t = this.t; if (!S || !eco) return { ok: false, err: 'state' };
    const lvlOk = need => this.lvl() >= need;
    const pay = (c, why) => eco.spend(Math.round(c), why) ? null : { ok: false, err: 'money' };
    switch (n) {
      case 'buy': {
        const P = EMP_PROPS[id]; if (!P) return { ok: false, err: 'unknown' }; if (S.own[id]) return { ok: false, err: 'owned' }; if (!lvlOk(P.lvl)) return { ok: false, err: 'lvl' };
        const e = pay(P.cost, 'empire'); if (e) return e;
        S.own[id] = { lvl: 0, prot: 0, dmg: false, since: this.now() }; this._log('buy', id); S.stats.paid += P.cost;
        app.events?.('empireBuy', { id }); return { ok: true };
      }
      case 'up': {
        const P = EMP_PROPS[id], o = S.own[id]; if (!P || !o) return { ok: false, err: 'unknown' }; if ((o.lvl | 0) >= EMP_UP.max) return { ok: false, err: 'max' };
        if (o.dmg) return { ok: false, err: 'dmg' };
        const c = P.cost * EMP_UP.cost[o.lvl | 0], e = pay(c, 'empire'); if (e) return e;
        o.lvl = (o.lvl | 0) + 1; S.stats.paid += c; this._log('up', id, o.lvl); return { ok: true, lvl: o.lvl };
      }
      case 'prot': {
        const P = EMP_PROPS[id], o = S.own[id]; if (!P || !o) return { ok: false, err: 'unknown' }; if ((o.prot | 0) >= EMP_PROT.max) return { ok: false, err: 'max' };
        const c = P.cost * EMP_PROT.cost[o.prot | 0], e = pay(c, 'empire'); if (e) return e;
        o.prot = (o.prot | 0) + 1; S.stats.paid += c; return { ok: true, prot: o.prot };
      }
      case 'repair': {
        const P = EMP_PROPS[id], o = S.own[id]; if (!P || !o || !o.dmg) return { ok: false, err: 'unknown' };
        const c = P.cost * EMP_RIVAL.repair, e = pay(c, 'empire'); if (e) return e;
        o.dmg = false; S.stats.paid += c; this._log('repair', id); return { ok: true };
      }
      case 'payoff': {   // Schutzgeld: Angriff abgewendet
        const A0 = S.att; if (!A0) return { ok: false, err: 'none' };
        const c = EMP_PROPS[A0.id].cost * EMP_RIVAL.pay, e = pay(c, 'rivals'); if (e) return e;
        S.att = null; S.stats.paid += c; this._log('payoff', A0.id, Math.round(c)); app.ui?.toast(t('emp.toast.payoff'), 'info'); return { ok: true };
      }
      case 'squad': {
        const A0 = S.att; if (!A0) return { ok: false, err: 'none' }; if (A0.squad) return { ok: false, err: 'sent' };
        const c = EMP_RIVAL.squad[0] + EMP_PROPS[A0.id].cost * EMP_RIVAL.squad[1], e = pay(c, 'rivals'); if (e) return e;
        A0.squad = true; S.stats.paid += c; app.ui?.toast(t('emp.toast.squad'), 'info'); return { ok: true };
      }
      case 'cont': {
        const C = EMP_CONTACTS[id]; if (!C) return { ok: false, err: 'unknown' };
        if (S.cont[id]) { delete S.cont[id]; this._log('contEnd', id); return { ok: true, on: false }; }
        if (!lvlOk(C.lvl)) return { ok: false, err: 'lvl' };
        const e = pay(C.day, 'contact'); if (e) return e;   // erster Tag sofort
        S.cont[id] = 1; this._log('cont', id); return { ok: true, on: true };
      }
      case 'guard': {
        const d = v === '-1' || v === -1 ? -1 : 1, nn = (S.guards | 0) + d;
        if (d > 0) { if (!eco.has('guardhouse')) return { ok: false, err: 'need' }; if (!lvlOk(EMP_GUARDS.lvl)) return { ok: false, err: 'lvl' }; if (nn > EMP_GUARDS.max) return { ok: false, err: 'max' };
          const e = pay(EMP_GUARDS.hire, 'guards'); if (e) return e; }
        if (nn < 0) return { ok: false, err: 'none' };
        S.guards = nn; app.events?.('guardsChanged', { n: nn }); return { ok: true, n: nn };
      }
      case 'car': {
        const C = LUX_CARS[id]; if (!C) return { ok: false, err: 'unknown' }; if (S.cars[id]) return { ok: false, err: 'owned' };
        if (!eco.has('garage3')) return { ok: false, err: 'need' }; if (!lvlOk(C.lvl)) return { ok: false, err: 'lvl' };
        if (Object.keys(S.cars).length >= 3) return { ok: false, err: 'full' };
        const e = pay(C.cost, 'lux'); if (e) return e;
        S.cars[id] = 1; this._log('car', id); app.events?.('carBought', { id }); return { ok: true };
      }
      case 'sellCar': {
        const C = LUX_CARS[id]; if (!C || !S.cars[id]) return { ok: false, err: 'unknown' };
        if (app.cars?.driving?.(id)) return { ok: false, err: 'driving' };
        delete S.cars[id]; eco.earn(Math.round(C.cost * .6), 'lux'); app.events?.('carSold', { id }); return { ok: true };
      }
      case 'trophy': {
        const T = LUX_TROPHIES[id]; if (!T) return { ok: false, err: 'unknown' }; if (S.troph[id]) return { ok: false, err: 'owned' };
        if (!eco.has('lounge')) return { ok: false, err: 'need' }; if (!lvlOk(T.lvl)) return { ok: false, err: 'lvl' };
        const e = pay(T.cost, 'lux'); if (e) return e;
        S.troph[id] = 1; this._log('troph', id); app.events?.('trophyBought', { id }); return { ok: true };
      }
      case 'slot': return this.slot(+id);
    }
    return { ok: false, err: 'unknown' };
  }
  // Spielautomat (Lounge): Einsatz → 3 Walzen (gewichteter Zufall aus eco.rand), Gewinn
  slot(bet) {
    const app = this.app, eco = app.eco, S = this.S;
    if (!eco.has('lounge')) return { ok: false, err: 'need' };
    if (!SLOT.bets.includes(bet)) return { ok: false, err: 'bet' };
    if (!eco.spend(bet, 'slot')) return { ok: false, err: 'money' };
    const W = SLOT.weights, sum = W.reduce((a, b) => a + b, 0);
    const roll = () => { let r = eco.rand() * sum; for (let i = 0; i < W.length; i++) { r -= W[i]; if (r < 0) return SLOT.reels[i]; } return SLOT.reels[0]; };
    const reels = [roll(), roll(), roll()];
    let mult = 0;
    if (reels[0] === reels[1] && reels[1] === reels[2]) mult = SLOT.pay3[reels[0]];
    else if (reels.filter(r => r === 'cherry').length === 2) mult = SLOT.pay2cherry;
    const win = bet * mult; if (win) eco.earn(win, 'slot');
    S.stats.slotIn += bet; S.stats.slotOut += win;
    app.events?.('slotSpin', { bet, win, reels });
    return { ok: true, reels, win, mult };
  }
  async uiAct(ds) {
    const app = this.app, t = this.t;
    if (ds.op === 'sel') { this.sel = ds.id; return; }
    const r = app.coop?.guest ? await app.coop.sync.call('empAct', [ds.op, ds.id ?? '', ds.v ?? '']) : this.act(ds.op, ds.id, ds.v);
    if (!r?.ok) { const k = 'emp.err.' + (r?.err || 'x'), s = t(k); app.ui?.toast(s !== k ? s : app.ui.err?.(r?.err) || r?.err, 'bad'); app.audio?.play('deny'); }
    else app.audio?.play(ds.op === 'buy' || ds.op === 'car' || ds.op === 'trophy' ? 'cash_out' : 'ui_click');
  }

  // ---------- Laptop-Reiter ----------
  _map() {
    const S = this.S, t = this.t, now = this.now(), L = this.lvl();
    // Hafenviertel: Wasser links/unten, Kais, Straßenraster, Viertel (dock, ind, old, center); eigene Halle als Stern
    let blocks = '';
    const dist = (x, y) => x < 66 ? 'dock' : y < 34 ? 'center' : x > 100 ? 'old' : 'ind';
    for (let x = 36; x < 158; x += 13) for (let y = 4; y < 96; y += 12) {
      if (x < 58 && y > 80) continue;
      const w = 10 - ((x * 7 + y * 3) % 3), h = 9 - ((x + y * 5) % 3);
      blocks += `<rect class="blk d-${dist(x, y)}" x="${x}" y="${y}" width="${w}" height="${h}" rx=".6"/>`;
    }
    const roads = [36, 49, 62, 75, 88, 101, 114, 127, 140, 153].map(x => `<path class="road s" d="M${x - 1.5} 0V100"/>`).join('')
      + [3, 15, 27, 39, 51, 63, 75, 87].map(y => `<path class="road s" d="M34 ${y - 1}H160"/>`).join('')
      + `<path class="road" d="M34 50H160"/><path class="road" d="M95 0V100"/>`;
    const water = `<path class="water" d="M0 0H32C30 20 34 34 30 48C27 60 33 70 30 82L60 84L62 100H0Z"/>`
      + [[20, 54, 12, 3], [18, 66, 14, 3], [24, 88, 26, 3], [14, 30, 16, 3]].map(([x, y, w, h]) => `<rect class="pier" x="${x}" y="${y}" width="${w}" height="${h}"/>`).join('');
    const lbls = [['dock', 40, 97], ['ind', 70, 37.5], ['old', 120, 98], ['center', 118, 3]].map(([d, x, y]) => `<text class="lbl" x="${x}" y="${y}">${esc(t('emp.d.' + d))}</text>`).join('');
    const home = `<g class="home" transform="translate(97 55)"><rect x="-3" y="-2" width="6" height="4" rx=".6"/><text y="-3.4" class="lbl" text-anchor="middle">${esc(t('emp.home'))}</text></g>`;
    const pins = EMP_PROP_IDS.map(id => {
      const P = EMP_PROPS[id], o = S.own[id], att = S.att?.id === id;
      const cls = att ? 'att' : o ? (o.dmg ? 'dmg' : 'own') : P.lvl > L ? 'lock' : 'free';
      return `<g class="pin ${cls}${this.sel === id ? ' sel' : ''}" data-act="empire" data-op="sel" data-id="${id}" transform="translate(${P.map[0]} ${P.map[1]})"><circle r="3.2"/><text y="1">${o ? '★' : P.lvl > L ? P.lvl : '$'}</text></g>`;
    }).join('');
    return `<svg viewBox="0 0 160 100">${water}${roads}${blocks}${lbls}${home}${pins}</svg>`;
  }
  _propCard(id) {
    const S = this.S, t = this.t, eco = this.app.eco, P = EMP_PROPS[id], o = S.own[id], L = this.lvl(), money0 = eco.S.money;
    const perk = P.perk ? t('emp.perk.' + id) : t('emp.perk.none');
    const btn = (op, label, cost, dis, cls = 'hz') => `<button class="btn sm ${cls}" data-act="empire" data-op="${op}" data-id="${id}"${dis || (cost != null && money0 < cost) ? ' disabled' : ''}>${esc(label)}${cost != null ? ' · ' + money(cost) : ''}</button>`;
    const pips = (n, m) => `<span class="em-pips">${Array.from({ length: m }, (_, i) => `<i class="${i < n ? 'on' : ''}"></i>`).join('')}</span>`;
    let body = '';
    if (!o) body = `<div class="em-row"><span>${esc(t('emp.inc'))}<small>${money(P.inc)} / ${esc(t('emp.dayU'))}</small></span>${P.lvl > L ? `<button class="btn sm ghost" disabled>${esc(t('lt.needLvl', { n: P.lvl }))}</button>` : btn('buy', t('emp.buy'), P.cost)}</div>`;
    else {
      const up = (o.lvl | 0) < EMP_UP.max ? btn('up', t('emp.up'), P.cost * EMP_UP.cost[o.lvl | 0], o.dmg) : `<small>${esc(t('emp.max'))}</small>`;
      const pr = (o.prot | 0) < EMP_PROT.max ? btn('prot', t('emp.prot'), P.cost * EMP_PROT.cost[o.prot | 0], false, 'ghost') : `<small>${esc(t('emp.max'))}</small>`;
      body = `<div class="em-row"><span>${esc(t('emp.inc'))}<small>${o.dmg ? esc(t('emp.dmgNo')) : money(this.incOf(id)) + ' / ' + esc(t('emp.dayU'))}</small></span></div>
        <div class="em-row"><span>${esc(t('emp.lvl'))} ${pips(o.lvl | 0, EMP_UP.max)}<small>${esc(t('emp.upHint'))}</small></span>${up}</div>
        <div class="em-row"><span>${esc(t('emp.protL'))} ${pips(o.prot | 0, EMP_PROT.max)}<small>${esc(t('emp.protHint', { p: Math.round(EMP_PROT.lose[o.prot | 0] * 100) }))}</small></span>${pr}</div>
        ${o.dmg ? `<div class="em-row"><span>${esc(t('emp.dmg'))}</span>${btn('repair', t('emp.repair'), P.cost * EMP_RIVAL.repair)}</div>` : ''}`;
    }
    return `<div class="em-card"><h4>${esc(t('emp.p.' + id))}${o ? `<span class="em-tag${o.dmg ? ' bad' : ''}">${esc(t(o.dmg ? 'emp.tagDmg' : 'emp.tagOwn'))}</span>` : ''}<small>${esc(t('emp.d.' + P.dist))}</small></h4>
      <p>${esc(t('emp.pd.' + id))}</p><p><b>${esc(t('emp.perkL'))}:</b> ${esc(perk)}</p>${body}</div>`;
  }
  render() {
    const S = this.S, t = this.t, eco = this.app.eco; if (!S) return '';
    const now = this.now(), L = this.lvl(), money0 = eco.S.money;
    if (!this.sel || !EMP_PROPS[this.sel]) this.sel = S.att?.id || EMP_PROP_IDS.find(id => S.own[id]) || EMP_PROP_IDS[0];
    const nOwn = EMP_PROP_IDS.filter(id => S.own[id]).length;
    const att = S.att ? (() => { const A0 = S.att, P = EMP_PROPS[A0.id], left = Math.max(0, Math.ceil(A0.until - now));
      const payC = P.cost * EMP_RIVAL.pay, sqC = EMP_RIVAL.squad[0] + P.cost * EMP_RIVAL.squad[1];
      return `<div class="em-card em-att"><h4>${esc(t('emp.attT', { name: t('emp.p.' + A0.id) }))}<small>${left} s</small></h4><p>${esc(t('emp.attD'))}</p>
        <div class="em-row"><button class="btn sm hz" data-act="empire" data-op="payoff"${money0 < payC ? ' disabled' : ''}>${esc(t('emp.payoff'))} · ${money(payC)}</button>
        <button class="btn sm ghost" data-act="empire" data-op="squad"${A0.squad || money0 < sqC ? ' disabled' : ''}>${esc(t(A0.squad ? 'emp.squadSent' : 'emp.squad'))}${A0.squad ? '' : ' · ' + money(sqC)}</button></div></div>`; })() : '';
    const conts = EMP_CONTACT_IDS.map(id => { const C = EMP_CONTACTS[id], on = !!S.cont[id], lock = C.lvl > L;
      return `<div class="em-row"><span><b>${esc(t('emp.c.' + id))}</b><small>${esc(t('emp.cd.' + id))} · ${money(C.day)} / ${esc(t('emp.dayU'))}</small></span>
        ${lock ? `<button class="btn sm ghost" disabled>${esc(t('lt.needLvl', { n: C.lvl }))}</button>` : `<button class="btn sm ${on ? 'ghost' : 'hz'}" data-act="empire" data-op="cont" data-id="${id}"${!on && money0 < C.day ? ' disabled' : ''}>${esc(t(on ? 'emp.cEnd' : 'emp.cStart'))}</button>`}</div>`; }).join('');
    const gh = eco.has('guardhouse'), g = S.guards | 0;
    const guards = `<div class="em-row"><span><b>${esc(t('emp.guards', { n: g, m: EMP_GUARDS.max }))}</b><small>${esc(gh ? t('emp.guardsD', { hire: money(EMP_GUARDS.hire), day: money(EMP_GUARDS.day), p: Math.round((1 - this.guardF()) * 100) }) : t('emp.guardsNeed'))}</small></span>
      <button class="btn sm ghost" data-act="empire" data-op="guard" data-v="-1"${g ? '' : ' disabled'}>−</button><button class="btn sm hz" data-act="empire" data-op="guard" data-v="1"${!gh || g >= EMP_GUARDS.max || EMP_GUARDS.lvl > L || money0 < EMP_GUARDS.hire ? ' disabled' : ''}>+</button></div>`;
    const cars = LUX_CAR_IDS.map(id => { const C = LUX_CARS[id], own = !!S.cars[id];
      const b = own ? `<button class="btn sm ghost" data-act="empire" data-op="sellCar" data-id="${id}">${esc(t('emp.sell', { n: money(C.cost * .6) }))}</button>`
        : !eco.has('garage3') ? `<button class="btn sm ghost" disabled>${esc(t('emp.needUp', { up: t('up.garage3') }))}</button>`
        : C.lvl > L ? `<button class="btn sm ghost" disabled>${esc(t('lt.needLvl', { n: C.lvl }))}</button>`
        : `<button class="btn sm hz" data-act="empire" data-op="car" data-id="${id}"${money0 < C.cost || Object.keys(S.cars).length >= 3 ? ' disabled' : ''}>${esc(t('emp.buy'))} · ${money(C.cost)}</button>`;
      return `<div class="em-card"><h4>${esc(C.name)}${own ? `<span class="em-tag">${esc(t('emp.tagOwn'))}</span>` : ''}</h4><p>${esc(t('emp.car.' + id))}</p>${b}</div>`; }).join('');
    const trophs = LUX_TROPHY_IDS.map(id => { const T = LUX_TROPHIES[id], own = !!S.troph[id], name = t('emp.gold', { name: WEAPONS[id]?.name || id });
      const b = own ? `<small>${esc(t('emp.onWall'))}</small>` : !eco.has('lounge') ? `<button class="btn sm ghost" disabled>${esc(t('emp.needUp', { up: t('up.lounge') }))}</button>`
        : T.lvl > L ? `<button class="btn sm ghost" disabled>${esc(t('lt.needLvl', { n: T.lvl }))}</button>`
        : `<button class="btn sm hz" data-act="empire" data-op="trophy" data-id="${id}"${money0 < T.cost ? ' disabled' : ''}>${esc(t('emp.buy'))} · ${money(T.cost)}</button>`;
      return `<div class="em-card"><h4>${esc(name)}${own ? `<span class="em-tag">${esc(t('emp.tagOwn'))}</span>` : ''}</h4>${b}</div>`; }).join('');
    const logs = S.log.map(l => `<li>${esc(t('emp.log.' + l.k, { name: l.id ? (EMP_PROPS[l.id] ? t('emp.p.' + l.id) : EMP_CONTACTS[l.id] ? t('emp.c.' + l.id) : LUX_CARS[l.id]?.name || WEAPONS[l.id]?.name || l.id) : '', n: l.n }))}</li>`).join('');
    return `<div class="tab-empire"><h3>${esc(t('lt.tab.empire'))}<small>${esc(t('emp.sub'))}</small></h3>
      <div class="em-top"><div class="em-kpi"><small>${esc(t('emp.kInc'))}</small><b>${money(this.incDay())}</b> / ${esc(t('emp.dayU'))}</div>
        <div class="em-kpi"><small>${esc(t('emp.kCost'))}</small><b>${money(this.costDay())}</b> / ${esc(t('emp.dayU'))}</div>
        <div class="em-kpi"><small>${esc(t('emp.kOwn'))}</small><b>${nOwn} / ${EMP_PROP_IDS.length}</b></div>
        <div class="em-kpi${S.att ? ' warn' : ''}"><small>${esc(t('emp.kRival'))}</small><b>${S.stats.won} : ${S.stats.lost}</b></div></div>
      <div class="em-main"><div><div class="em-map">${this._map()}</div>${logs ? `<div class="em-sec">${esc(t('emp.logT'))}</div><ul class="em-log">${logs}</ul>` : ''}</div>
        <div class="em-side">${att}${this._propCard(this.sel)}</div></div>
      <div class="em-sec">${esc(t('emp.secPower'))}</div><div class="em-card">${conts}</div>
      <div class="em-sec">${esc(t('emp.secGuard'))}</div><div class="em-card">${guards}</div>
      <div class="em-sec">${esc(t('emp.secCars'))}</div><div class="em-grid">${cars}</div>
      <div class="em-sec">${esc(t('emp.secTroph'))}</div><div class="em-grid">${trophs}</div></div>`;
  }
  // Tests
  state() { return JSON.parse(JSON.stringify(this.S)); }
}
