// Gestaltung von Halle 1, Halle 2 und Labor (Leon 03.12.2026): Laptop-Reiter „Gestalten“.
// Farben: Wände, Ziegel, Träger, Boden, Akzente, Holz (Labor) – Material-Klone je Bereich aus assets.js (data.js STYLE_SURF) – und
// der Farbton der weißen Lampen je Bereich (bunte Lampen wie Grow-Licht, Alarm, Blaulicht bleiben).
// Zustand in eco.S.style (gespeichert; im Koop über den Wirtschaftsstand bei den Gästen): own {'art.id': 1}, sel {bereich: {platz: id}}.
// Aktionen beim Host: app.styleAct('pick', bereich, platz, id) kauft bei Bedarf (Preis, Ruf-Stufe) und wählt · ('reset', bereich).
// Gast: dieselben Aufrufe per RPC (coopsync rpc 'styleAct'). Darstellung folgt jeder Änderung von eco.S.style (Laden, Koop, Neues Spiel).
// Vorschau: Klick auf eine nicht gekaufte Farbe zeigt sie sofort (nur lokal); „Kaufen“ übernimmt, „Verwerfen“/Reiter verlassen setzt zurück.
// Firmenname & Logo (brand.js): eco.S.style.brand {on, name, sym, c1, c2, bg, font}; ('signs') kauft die Schilder, ('brand', {…}) ändert gratis.
import * as THREE from 'three';
import * as A from './assets.js';
import { STYLE_AREAS, STYLE_SURF, STYLE_KINDS, BRAND, DECOR, DECOR_MAX } from './data.js';
import { Signs, drawBadge, drawSym } from './brand.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const money = n => '$' + Math.round(n).toLocaleString('en-US');
const LIGHT_MIX = .85;   // Anteil des gewählten Farbtons am Lampenlicht
const CSS = `
.tab-style .sy-areas{display:flex;gap:8px;margin:0 0 12px}
.tab-style .sy-areas button{flex:1;padding:9px 10px;border-radius:9px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.04);color:inherit;font:inherit;cursor:pointer;text-align:left}
.tab-style .sy-areas button.on{background:rgba(255,211,77,.14);border-color:rgba(255,211,77,.6)}
.tab-style .sy-areas button.lock{opacity:.45;cursor:default}
.tab-style .sy-areas small{display:block;opacity:.65;font-size:11px}
.tab-style .sy-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tab-style .sy-slot{background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.08);border-radius:10px;padding:10px 12px}
.tab-style .sy-slot h5{margin:0 0 8px;display:flex;justify-content:space-between;align-items:baseline}
.tab-style .sy-slot h5 small{opacity:.65;font-weight:400}
.tab-style .sy-sw{display:flex;flex-wrap:wrap;gap:6px}
.tab-style .sy-sw button{position:relative;width:49px;height:46px;border-radius:9px;border:2px solid rgba(255,255,255,.12);cursor:pointer;padding:0;background:#555}
.tab-style .sy-sw button.on{border-color:#ffd34d;box-shadow:0 0 0 2px rgba(255,211,77,.35)}
.tab-style .sy-sw button.pv{border-color:#7fd0ff;box-shadow:0 0 0 2px rgba(127,208,255,.4)}
.tab-style .sy-sw button.orig{background:repeating-linear-gradient(135deg,#5a5a5a 0 6px,#6d6d6d 6px 12px)}
.tab-style .sy-sw button i{position:absolute;left:2px;right:2px;bottom:2px;font-size:10px;font-weight:600;line-height:14px;font-style:normal;letter-spacing:0;white-space:nowrap;overflow:hidden;background:rgba(0,0,0,.6);color:#fff;border-radius:4px;text-align:center}
.tab-style .sy-sw button.lk{opacity:.4;cursor:not-allowed}
.tab-style .sy-sw button.lk i{background:rgba(120,0,0,.7)}
.tab-style .sy-pv{display:flex;align-items:center;gap:10px;margin:0 0 12px;padding:9px 12px;border-radius:9px;background:rgba(127,208,255,.1);border:1px solid rgba(127,208,255,.45)}
.tab-style .sy-pv span{flex:1}
.tab-style .sy-note{opacity:.7;font-size:12px;margin:10px 0 0}
.tab-style .sy-brand{margin:14px 0 0;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:12px}
.tab-style .sy-brand img{width:100%;border-radius:8px;display:block;box-shadow:0 4px 14px rgba(0,0,0,.4)}
.tab-style .sy-brand .sy-row{display:flex;align-items:center;gap:8px;margin:0 0 8px;flex-wrap:wrap}
.tab-style .sy-brand .sy-row>span{width:84px;opacity:.75;font-size:12px}
.tab-style .sy-brand input[type=search]{flex:1;min-width:0;padding:7px 10px;border-radius:7px;border:1px solid rgba(255,255,255,.15);background:rgba(0,0,0,.3);color:inherit;font:inherit;text-transform:uppercase;letter-spacing:.04em}
.tab-style .sy-sym{width:38px;height:38px;border-radius:8px;border:2px solid rgba(255,255,255,.12);background:#1d1e20 center/70% no-repeat;cursor:pointer;padding:0}
.tab-style .sy-sym.on,.tab-style .sy-dot.on,.tab-style .sy-font.on{border-color:#ffd34d;box-shadow:0 0 0 2px rgba(255,211,77,.35)}
.tab-style .sy-dot{width:24px;height:24px;border-radius:50%;border:2px solid rgba(255,255,255,.2);cursor:pointer;padding:0}
.tab-style .sy-font{padding:6px 12px;border-radius:7px;border:2px solid rgba(255,255,255,.12);background:rgba(255,255,255,.04);color:inherit;cursor:pointer}
.tab-style .sy-buy{display:flex;align-items:center;gap:10px;margin:10px 0 0}
.tab-style .sy-buy small{opacity:.7}
.tab-style .sy-dec{display:grid;grid-template-columns:repeat(auto-fill,minmax(132px,1fr));gap:8px;margin-top:8px}
.tab-style .sy-dc{position:relative;padding:0;border-radius:9px;border:2px solid rgba(255,255,255,.1);background:#22262b;color:inherit;cursor:pointer;overflow:hidden;text-align:left}
.tab-style .sy-dc:hover:not(:disabled){border-color:#ffd34d}
.tab-style .sy-dc:disabled{cursor:default;opacity:.55}
.tab-style .sy-dc img{width:100%;aspect-ratio:1;display:block;background:#2b3036}
.tab-style .sy-dc b{display:block;font-size:13px;padding:5px 8px 0}
.tab-style .sy-dc small{display:block;font-size:11px;opacity:.75;padding:0 8px 6px}
.tab-style .sy-dc i{position:absolute;top:6px;right:6px;font-style:normal;font-size:10px;background:rgba(0,0,0,.6);border-radius:5px;padding:1px 5px}
`;

export class Custom {
  constructor() { this.name = 'custom'; this.orig = new Map(); this.sig = ''; this.prev = null; this.area = 'hall'; this.lt = 0; this.lights = []; this.panel = null; }
  init(app) {
    this.app = app;
    this.boxes = Object.fromEntries(Object.entries(STYLE_AREAS).map(([k, a]) => [k, new THREE.Box3(new THREE.Vector3(...a.box[0]), new THREE.Vector3(...a.box[1]))]));
    if (!document.getElementById('custom-css')) { const s = document.createElement('style'); s.id = 'custom-css'; s.textContent = CSS; document.head.appendChild(s); }
    app.styleAct = (n, ...a) => this.act(n, ...a);
    try { this.signs = new Signs(app); } catch (e) { console.error('[custom] Schilder', e); }
    const ui = app.ui; if (!ui) return;
    (ui.extInputs ||= {}).styName = (el, done) => { if (done) this.uiAct({ op: 'brand', k: 'name', v: el.value }); else { this.typed = el.value; this._pvImg(); } };
    (ui.extTabs ||= []).push({ id: 'style', icon: 'brush', render: () => this.render() });
    (ui.extActs ||= {}).style = async ds => this.uiAct(ds);
  }
  get S() { return this.app.eco?.S?.style; }
  get t() { return this.app.t; }
  // ---------- Regeln ----------
  opt(kind, id) { return STYLE_KINDS[kind]?.[id] || null; }
  slots(area) { return { ...(STYLE_SURF[area] || {}), light: [null, null, 'light'] }; }
  kindOf(area, slot) { return this.slots(area)[slot]?.[2] || null; }
  owned(kind, id) { return id === 'orig' || !!this.S?.own?.[kind + '.' + id]; }
  open(area) { const need = STYLE_AREAS[area]?.need; return !need || !!this.app.eco?.has(need); }
  choice(area, slot) {
    if (this.prev && this.prev.area === area && this.prev.slot === slot) return this.prev.id;
    const id = this.S?.sel?.[area]?.[slot]; return id && this.opt(this.kindOf(area, slot), id) ? id : 'orig';
  }
  // Host: Aktion ausführen (Gast ruft per RPC)
  act(n, area, slot, id) {
    const eco = this.app.eco, S = this.S; if (!eco || !S) return { ok: false, err: 'x' };
    if (n === 'reset') { if (!STYLE_AREAS[area]) return { ok: false, err: 'x' }; S.sel[area] = {}; this.app.events?.('style', { area }); return { ok: true }; }
    if (n === 'decor') return this.app.hdecor ? this.app.hdecor.act(area) : { ok: false, err: 'x' };   // Deko (hdecor.js prüft alles)
    if (n === 'signs') {
      if (S.brand.on) return { ok: true, cost: 0 };
      if (BRAND.lvl > eco.level()) return { ok: false, err: 'level', lvl: BRAND.lvl };
      if (!eco.spend(BRAND.cost, 'style:brand.signs')) return { ok: false, err: 'money' };
      S.brand.on = true; this.app.events?.('style', { brand: 'signs' }); return { ok: true, cost: BRAND.cost };
    }
    if (n === 'brand') {   // area = {name|sym|c1|c2|bg|font}; alles geprüft, gratis
      const p = area && typeof area === 'object' ? area : {}, B = S.brand;
      if (typeof p.name === 'string') B.name = p.name.replace(/[\u0000-\u001f<>]/g, '').slice(0, BRAND.maxLen).trim();
      if (BRAND.syms.includes(p.sym)) B.sym = p.sym;
      for (const k of ['c1', 'c2', 'bg']) if (BRAND.cols.includes(p[k])) B[k] = p[k];
      if (BRAND.fonts.includes(p.font)) B.font = p.font;
      return { ok: true };
    }
    if (n !== 'pick') return { ok: false, err: 'x' };
    const kind = this.kindOf(area, slot), o = this.opt(kind, id);
    if (!STYLE_AREAS[area] || !kind || !o) return { ok: false, err: 'x' };
    if (!this.open(area)) return { ok: false, err: 'area' };
    let cost = 0;
    if (!this.owned(kind, id)) {
      if (o[4] > eco.level()) return { ok: false, err: 'level', lvl: o[4] };
      if (!eco.spend(o[3], 'style:' + kind + '.' + id)) return { ok: false, err: 'money' };
      S.own[kind + '.' + id] = 1; cost = o[3];
    }
    (S.sel[area] ||= {})[slot] = id;
    this.app.events?.('style', { area, slot, id, cost });
    return { ok: true, cost };
  }
  // ---------- Darstellung ----------
  _orig(m) { let g = this.orig.get(m); if (!g) this.orig.set(m, g = { c: m.color.clone(), r: m.roughness, mt: m.metalness, e: m.emissive?.clone() }); return g; }
  apply() {
    for (const area in STYLE_SURF) for (const slot in STYLE_SURF[area]) {
      const kind = STYLE_SURF[area][slot][2], o = this.opt(kind, this.choice(area, slot)) || this.opt(kind, 'orig');
      for (const m of A.styleMaterials(area + '.' + slot)) {
        const g = this._orig(m);
        if (o[0]) m.color.set(o[0]); else m.color.copy(g.c);
        m.roughness = o[1] ?? g.r; m.metalness = o[2] ?? g.mt;
      }
    }
    // Leuchtflächen der Lampen (ein gemeinsames Material) folgen dem Licht von Halle 1
    const T = this._tint('hall');
    for (const m of A.allMaterials()) if (m.name === 'light_warm' && m.emissive) { const g = this._orig(m); m.emissive.copy(g.e); if (T) m.emissive.lerp(T, LIGHT_MIX); }
    this._scan(); this._tintLights();
  }
  _tint(area) { const o = this.opt('light', this.choice(area, 'light')); return o?.[0] ? new THREE.Color(o[0]) : null; }
  // Lampen der Bereiche sammeln (alle 3 s; neue Lampen nach Ausbau, Labor-Pool)
  _scan() {
    const out = [], flash = this.app.fx?.flashL, p = new THREE.Vector3();
    this.app.scene.traverse(L => {
      if (!(L.isPointLight || L.isSpotLight) || L === flash || L.parent?.name === 'lightpool') return;
      L.getWorldPosition(p); for (const a in this.boxes) if (this.boxes[a].containsPoint(p)) { out.push([L, a]); break; }
    });
    this.lights = out;
  }
  _tintLights() {
    const T = {}; for (const a in STYLE_AREAS) T[a] = this._tint(a);
    for (const [L, a] of this.lights) {
      const u = L.userData;
      if (u.scA && !L.color.equals(u.scA)) u.sc0 = null;   // Besitzer (z. B. Labor-Pool) hat die Farbe neu gesetzt
      if (!u.sc0) u.sc0 = L.color.clone();
      const s = u.sc0.clone().convertLinearToSRGB(), chroma = Math.max(s.r, s.g, s.b) - Math.min(s.r, s.g, s.b);
      if (!T[a] || chroma > .62) { if (u.scA) { L.color.copy(u.sc0); u.scA = null; } continue; }
      L.color.copy(u.sc0).lerp(T[a], LIGHT_MIX); u.scA = (u.scA || new THREE.Color()).copy(L.color);
    }
  }
  frame(dt) {
    const S = this.S; if (!S) return;
    this.signs?.update(S.brand);
    const sig = JSON.stringify(S.sel) + '|' + (this.prev ? this.prev.area + this.prev.slot + this.prev.id : '');
    if (sig !== this.sig) { this.sig = sig; this.apply(); return; }
    this.lt += dt; if (this.lt > 3) { this.lt = 0; this._scan(); }
    this._tintLights();
    if (this.prev && (this.app.ui?.mode !== 'laptop' || this.app.ui?.tab !== 'style')) this.prev = null;   // Vorschau endet mit dem Reiter
  }
  refresh() { this.sig = ''; }
  // ---------- Laptop-Reiter ----------
  render() {
    const t = this.t, eco = this.app.eco, S = this.S; if (!S) return '';
    if (!this.open(this.area)) this.area = 'hall';
    const areas = Object.keys(STYLE_AREAS).map(a => {
      const op = this.open(a), sub = op ? t('sty.areaSub', { n: Object.keys(this.slots(a)).filter(s => this.choice(a, s) !== 'orig').length }) : t('sty.areaLock', { up: t('up.' + STYLE_AREAS[a].need) });
      return `<button class="${this.area === a ? 'on' : ''}${op ? '' : ' lock'}" data-act="style" data-op="area" data-a="${a}"${op ? '' : ' disabled'}><b>${esc(t('sty.area.' + a))}</b><small>${esc(sub)}</small></button>`;
    }).join('');
    let pv = '';
    if (this.prev) {
      const o = this.opt(this.kindOf(this.prev.area, this.prev.slot), this.prev.id), can = eco.S.money >= o[3];
      pv = `<div class="sy-pv"><span><b>${esc(t('sty.preview'))}</b> · ${esc(t('sty.slot.' + this.prev.slot))}: ${esc(t('sty.c.' + this.prev.id))}</span>
        <button class="btn hz sm" data-act="style" data-op="buy"${can ? '' : ' disabled'}>${esc(t('sty.buy', { n: money(o[3]) }))}</button>
        <button class="btn ghost sm" data-act="style" data-op="drop">${esc(t('sty.drop'))}</button></div>`;
    }
    const L = eco.level(), area = this.area;
    const slots = Object.entries(this.slots(area)).map(([slot, def]) => {
      const kind = def[2], cur = this.choice(area, slot), set = this.S.sel?.[area]?.[slot] || 'orig';
      const sw = Object.entries(STYLE_KINDS[kind]).map(([id, o]) => {
        const own = this.owned(kind, id), lk = !own && o[4] > L, cls = [id === 'orig' ? 'orig' : '', id === set ? 'on' : '', this.prev && cur === id && id !== set ? 'pv' : '', lk ? 'lk' : ''].join(' ');
        const tag = own ? (id === set ? '✓' : '') : lk ? t('sty.lvl', { n: o[4] }) : money(o[3]);
        return `<button class="${cls}" style="${o[0] ? 'background:' + o[0] : ''}" title="${esc(t('sty.c.' + id))}${own ? '' : ' · ' + (lk ? t('sty.lvl', { n: o[4] }) : money(o[3]))}" data-act="style" data-op="pick" data-s="${slot}" data-id="${id}"${lk ? ' disabled' : ''}>${tag ? `<i>${esc(tag)}</i>` : ''}</button>`;
      }).join('');
      return `<div class="sy-slot"><h5>${esc(t('sty.slot.' + slot))}<small>${esc(t('sty.c.' + cur))}</small></h5><div class="sy-sw">${sw}</div></div>`;
    }).join('');
    return `<h3>${esc(t('lt.tab.style'))}<small>${esc(t('sty.sub'))}</small></h3><div class="sy-areas">${areas}</div>${pv}<div class="sy-grid">${slots}</div>
      <p class="sy-note">${esc(t('sty.note'))} <button class="btn ghost sm" data-act="style" data-op="reset">${esc(t('sty.reset'))}</button></p>${this.renderBrand()}${this.renderDecor()}`;
  }
  // Firmenname & Logo: Vorschau (Leuchtkasten), Name, Zeichen, Farben, Schrift, Schilder kaufen
  _pvImg() { const B = { ...this.S.brand, ...(this.typed != null ? { name: this.typed } : {}) }; this._pvCv ||= document.createElement('canvas'); drawBadge(this._pvCv, B, 'wide'); const url = this._pvCv.toDataURL('image/png'); const img = document.getElementById('styPv'); if (img) img.src = url; return url; }
  _symUrl(sym) { (this._sym ||= {}); if (!this._sym[sym]) { const c = document.createElement('canvas'); c.width = c.height = 64; drawSym(c.getContext('2d'), sym, 32, 32, 24, '#e7b21e'); this._sym[sym] = c.toDataURL(); } return this._sym[sym]; }
  renderBrand() {
    const t = this.t, B = this.S.brand, eco = this.app.eco; this.typed = null;
    const dots = k => BRAND.cols.map(c => `<button class="sy-dot${B[k] === c ? ' on' : ''}" style="background:${c}" data-act="style" data-op="brand" data-k="${k}" data-v="${c}" title="${c}"></button>`).join('');
    const syms = BRAND.syms.map(s => `<button class="sy-sym${B.sym === s ? ' on' : ''}" style="${s === 'none' ? '' : `background-image:url(${this._symUrl(s)})`}" data-act="style" data-op="brand" data-k="sym" data-v="${s}" title="${esc(t('sty.sym.' + s))}">${s === 'none' ? '–' : ''}</button>`).join('');
    const fonts = BRAND.fonts.map(f => `<button class="sy-font${B.font === f ? ' on' : ''}" style="font-family:${f === 'stencil' ? "'Black Ops One'" : "'Barlow Condensed';font-weight:700"}" data-act="style" data-op="brand" data-k="font" data-v="${f}">${esc(t('sty.font.' + f))}</button>`).join('');
    const lk = BRAND.lvl > eco.level();
    const buy = B.on ? `<div class="sy-buy">✓ <small>${esc(t('sty.signsOn'))}</small></div>`
      : `<div class="sy-buy"><button class="btn hz sm" data-act="style" data-op="signs"${lk || eco.S.money < BRAND.cost ? ' disabled' : ''}>${esc(lk ? t('sty.lvl', { n: BRAND.lvl }) : t('sty.signsBuy', { n: money(BRAND.cost) }))}</button><small>${esc(t('sty.signsWhat'))}</small></div>`;
    return `<div class="sy-slot" style="margin-top:14px"><h5>${esc(t('sty.brand'))}<small>${esc(t('sty.brandSub'))}</small></h5><div class="sy-brand">
      <div><img id="styPv" src="${this._pvImg()}" alt="">${buy}</div>
      <div><div class="sy-row"><span>${esc(t('sty.name'))}</span><input type="search" id="styName" data-extin="styName" maxlength="${BRAND.maxLen}" value="${esc(B.name)}" placeholder="CRATE & CALIBER" autocomplete="off" spellcheck="false"></div>
        <div class="sy-row"><span>${esc(t('sty.sym'))}</span>${syms}</div>
        <div class="sy-row"><span>${esc(t('sty.c1'))}</span>${dots('c1')}</div>
        <div class="sy-row"><span>${esc(t('sty.c2'))}</span>${dots('c2')}</div>
        <div class="sy-row"><span>${esc(t('sty.bg'))}</span>${dots('bg')}</div>
        <div class="sy-row"><span>${esc(t('sty.font'))}</span>${fonts}</div></div></div></div>`;
  }
  // Deko aufstellen (hdecor.js): Karten mit Vorschaubild; Klick → Laptop zu, Platzieren mit Geisterbild
  renderDecor() {
    const t = this.t, eco = this.app.eco, H = this.app.hdecor; if (!H?.has()) return '';
    const n = (this.S.decor || []).length, lv = eco.level();
    const cards = Object.entries(DECOR).map(([k, d]) => {
      const lk = d.lvl > lv, poor = eco.S.money < d.cost, full = n >= DECOR_MAX;
      return `<button class="sy-dc" data-act="style" data-op="decor" data-k="${k}"${lk || poor || full ? ' disabled' : ''} title="${esc(t('dec.d.' + k))}">
        <img src="${H.thumb(k)}" alt=""><i>${esc(t(d.kind === 'wall' ? 'dec.wall' : 'dec.floor'))}</i><b>${esc(t('dec.k.' + k))}</b><small>${lk ? esc(t('sty.lvl', { n: d.lvl })) : money(d.cost)}</small></button>`;
    }).join('');
    return `<div class="sy-slot" style="margin-top:14px"><h5>${esc(t('dec.title'))}<small>${esc(t('dec.count', { n, m: DECOR_MAX }))}</small></h5>
      <p class="sy-note" style="margin:0">${esc(t('dec.help'))}</p><div class="sy-dec">${cards}</div></div>`;
  }
  async uiAct(ds) {
    const app = this.app, ui = app.ui, t = this.t, call = (...a) => app.coop?.guest ? app.coop.sync.call('styleAct', a) : this.act(...a);
    const err = r => { if (r?.ok) return; ui.toast(t(r?.err === 'money' ? 'err.money' : r?.err === 'level' ? 'sty.errLvl' : 'sty.errX', { n: r?.lvl }), 'bad'); app.audio?.play('deny'); };
    if (ds.op === 'brand') { const r = await call('brand', { [ds.k]: ds.v }); err(r); if (r?.ok) app.audio?.play('ui_click'); return; }
    if (ds.op === 'decor') { if (app.hdecor?.begin(ds.k)) { ui.closeLaptop?.(); app.audio?.play('ui_click'); } return; }
    if (ds.op === 'signs') { const r = await call('signs'); err(r); if (r?.ok && r.cost) { app.audio?.play('cash_out'); ui.toast(t('sty.signsDone'), 'good'); } return; }
    if (ds.op === 'area') { if (this.open(ds.a)) { this.area = ds.a; this.prev = null; } return; }
    if (ds.op === 'drop') { this.prev = null; return; }
    if (ds.op === 'reset') { this.prev = null; err(await call('reset', this.area)); return; }
    if (ds.op === 'buy' && this.prev) { const p = this.prev; this.prev = null; const r = await call('pick', p.area, p.slot, p.id); err(r); if (r?.ok) { app.audio?.play('cash_out'); ui.toast(t('sty.bought', { n: money(r.cost) }), 'good'); } return; }
    if (ds.op === 'pick') {
      const area = this.area, kind = this.kindOf(area, ds.s);
      if (!kind || !this.opt(kind, ds.id)) return;
      if (this.owned(kind, ds.id)) { this.prev = null; err(await call('pick', area, ds.s, ds.id)); app.audio?.play('ui_click'); return; }
      this.prev = { area, slot: ds.s, id: ds.id };   // Vorschau (nur lokal)
    }
  }
}
