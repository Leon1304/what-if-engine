// Logistik-Hilfen (Leon 03.12.2026, „alle“ zehn Vorschläge) – Modul app.logi:
//  1 Lager-Reiter im Laptop (Bestand, Orte, Suche, „Zeigen“ → Fach leuchtet + Wegweiser)
//  2 Pick-to-Light: Fächer mit Ware für offene Auftragskisten leuchten grün (passt genau) bzw. gelb (Rohware: Bausatz, Waffe ohne Aufsätze, nötiger Mod)
//  3 Füllstand: Fach ansehen zeigt Stück/Füllung (zones.js Prompt), Fächer mit Etikett, aber leer, leuchten rot
//  4 Mindestbestand je Etikett-Ware im Lager-Reiter (Software-Regel „Nachbestellen“, eco.rules.reorder)
//  5 Bau-Tafel über jeder Werkbank: aktives Tablett, Fächer, Mod-Schale, für welchen Auftrag
//  6 Fehlendes für offene Aufträge: shortfall() rechnet Lager, Werkbank, Hände und unterwegs Bestelltes ab (auch ui.needCart);
//    E auf die Bau-Tafel legt es in den Warenkorb
//  7 Ausbau „Direkt in die Kiste“ (directpack): fertige Waffe für einen Auftrag landet gleich in dessen offener Kiste (stations.finishKit)
//  8 Lieferschein an jeder offenen Auftragskiste: was fehlt und in welchem Fach es liegt
//  9 Lkw: freie Ladeplätze auf der Pritsche markiert, Ladung „1 / 4“ und Abfahrt-Countdown (Software „Automatisch losschicken“)
// 10 Wegweiser beim Tragen: Ware mit Etikett-Fach in der Hand → Pfeil im HUD + Markierung am Fach
// Alles wird nur angezeigt/berechnet; gespeichert wird nichts Eigenes (Mindestbestand = vorhandene Regel, Ausbau = eco).
// Test: node crate/tools/logi-test.mjs → LOGI OK
import * as THREE from 'three';
import { kindId, slotKind } from './assets.js';
import { pack } from './layout.js';
import { kindOf, WEAPONS } from './data.js';
import { itemName, lineName } from './interact.js';
import { getLang } from './i18n.js';
import { padDom } from './gamepad.js';

const UP = new THREE.Vector3(0, 1, 0), _v = new THREE.Vector3(), _w = new THREE.Vector3(), _q = new THREE.Quaternion();
const COL = { find: '#33d6ff', sort: '#33d6ff', pick: '#3ee06a', raw: '#ffb22e', empty: '#ff4b3a' };
const PRIO = { find: 5, sort: 4, pick: 3, raw: 2, empty: 1 };
const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const BOARD = { w: .62, h: .42, y: 1.95 };   // Bau-Tafel über der Werkbank (Lochwand-Mitte, über dem Klemmbrett)
const SHEET = { w: .5, h: .38 };   // Lieferschein innen am Deckel (offen = zum Spieler gedreht, groß lesbar)

export class Logistics {
  constructor() {
    this.name = 'logi'; this.state = new Map(); this.bars = new Map(); this.t = 0; this.find = null; this.q = ''; this.sheets = new Map(); this.boards = []; this.ghosts = []; this.truckTags = [];
    this.target = null; this.boardT = 0; this.sheetT = 0;
  }
  init(app) {
    this.app = app; app.logi = this;
    this.mats = Object.fromEntries(Object.entries(COL).map(([k, c]) => [k, new THREE.MeshBasicMaterial({ color: c, toneMapped: false, transparent: true, opacity: .95 })]));
    this.barGeo = new THREE.BoxGeometry(1, .016, .012);
    // Markierung am Zielfach (Suche/Wegweiser): Pfeil + Ring, pulsiert
    this.marker = new THREE.Group(); this.marker.visible = false; app.scene.add(this.marker);
    const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: arrowTex(), color: COL.find, depthTest: false, transparent: true, toneMapped: false })); sp.scale.set(.5, .5, 1); sp.renderOrder = 9; this.marker.add(sp); this.arrow = sp;
    // HUD-Wegweiser
    const css = document.createElement('style'); css.textContent = CSS; document.head.appendChild(css);
    this.dir = document.createElement('div'); this.dir.className = 'h-dir'; this.dir.hidden = true; document.getElementById('hud')?.appendChild(this.dir);
    // Laptop-Reiter „Lager“
    const ui = app.ui;
    (ui.extTabs ||= []).push({ id: 'stock', icon: 'crate', render: () => this.renderTab(), badge: () => { const n = this.emptyLabeled().length; return n ? `<sup class="bad">${n}</sup>` : ''; } });
    (ui.extActs ||= {}).logiFind = async ds => { this.show(ds.k); };
    ui.extActs.logiMin = async ds => { const k = ds.k, cur = app.eco.rules().reorder[k] || 0, n = ds.set != null ? +ds.set : clamp(cur + +ds.n, 0, 999); app.eco.setRule('reorder', { [k]: n }); };
    ui.extActs.logiNeed = async () => { this.toCart(); };
    document.addEventListener('input', e => { if (e.target?.id === 'stQ') { this.q = e.target.value; const L = document.querySelector('#laptop .st-list'); if (L) { L.innerHTML = this.listHtml(); padDom(L); } } });
    // Werkbank-Tafel: E = Fehlendes in den Warenkorb
    app.hooks.push({ owner: 'logi', use: ia => this._boardUse(ia), prompt: (ia, P) => this._boardPrompt(ia, P) });
    app.on((name, d) => { if (name === 'newGame' || name === 'loaded') { this.find = null; this.clearSheets(); this.t = this.boardT = this.sheetT = 0; } if (name === 'upgrade' && d?.id === 'directpack' && app.settings.hints === false) app.ui?.toast(app.t('logi.directOn'), 'good'); });   // Toast nur ohne Erstmals-Hinweise
  }
  t_(k, v) { return this.app.t(k, v); }
  // ---------- Fächer: Namen ----------
  slotName(s) {
    const t = this.app.t; if (!s) return '';
    if (s.kind === 'wcrate') return t('logi.where.crate');
    const [sp, mk] = String(s.id).split(':'), n = (sp.match(/\d+/) || [''])[0];
    if (s.kind === 'hrack') return t('logi.where.hrack', { n, p: +((mk.match(/\d+/g) || [0]).pop()) + 1 });
    if (s.kind === 'xshelf') return t('logi.where.shelf');
    const [, L, f] = mk.match(/slot_(\d+)_(\d+)/) || [];
    return t('logi.where.rack', { n, l: +L + 1, f: +f + 1 });
  }
  shortSlot(s) { return this.slotName(s).replace(/ · /g, '·'); }
  allSlots() { const Z = this.app.zones; return Z ? Z.slots().concat(Z.app.woodcrate?.slots?.() || []) : []; }
  // ---------- Bedarf offener Aufträge ----------
  // Zeilen, die in offenen Kisten noch fehlen (Kiste da: Inhalt abgezogen) → [{ cid, key, mods, qty }]
  openNeeds(onlyCid = null) {
    const a = this.app, out = [];
    for (const c of a.eco?.contracts?.() || []) {
      if (c.status !== 'open' || (onlyCid != null && c.id !== onlyCid)) continue;
      const C = a.cases.ofContract(c.id), rem = C && C.state === 'world' && !C.sealed ? a.cases.status(C).rem : c.lines;
      for (const l of rem) if (l.qty > 0) out.push({ cid: c.id, key: l.key, mods: [...(l.mods || [])], qty: l.qty });
    }
    return out;
  }
  // Verfügbares: Ware in der Halle (Regale, Boden, Werkbank, Lochwand, Hände – nicht in Auftragskisten) + unterwegs Bestelltes
  available() {
    const a = this.app, av = new Map(), add = (k, n = 1) => av.set(k, (av.get(k) || 0) + n);
    const inCase = new Set(); for (const C of a.cases.all()) if (C.state === 'world' && !C.sealed) for (const it of a.cases.itemsIn(C)) inCase.add(it.id);
    for (const it of a.items.map.values()) if (['free', 'mount', 'bench', 'hand'].includes(it.state) && !inCase.has(it.id)) add(kindId(it.key, it.mods || []));
    for (const b of a.stations?.benches || []) if (b.cur && !b.cur.used) add('k:' + b.cur.wid);
    for (const o of a.eco?.S.orders || []) for (const l of o.lines || []) add(l.key, l.qty);
    return av;
  }
  // Was für alle offenen Aufträge fehlt (nach Abzug von allem Verfügbaren) → { shopKey: Anzahl }; kits = Waffen als Bausatz
  shortfall(kits = true) {
    const a = this.app, eco = a.eco, av = this.available(), out = {};
    const take = (k, n) => { const h = av.get(k) || 0, u = Math.min(h, n); av.set(k, h - u); return n - u; };
    const buy = (k, n) => { if (n > 0 && eco.unlocked(k) && kindOf(k).buyable) out[k] = (out[k] || 0) + n; };
    for (const l of this.openNeeds()) {
      const k = kindOf(l.key);
      if (k.t !== 'w') { buy(l.key, take(kindId(l.key, l.mods), l.qty)); continue; }
      let r = take(kindId(l.key, l.mods), l.qty); if (!r) continue;   // fertig ausgerüstete Waffe vorhanden
      const raw = r; r = take(l.key, r); r = take('k:' + k.id, r);    // Grundwaffe oder Bausatz
      buy(kits && eco.unlocked('k:' + k.id) ? 'k:' + k.id : l.key, r);
      for (const m of l.mods) buy('m:' + m, take('m:' + m, raw));
    }
    return out;
  }
  toCart() {
    const ui = this.app.ui, add = this.shortfall(true), n = Object.values(add).reduce((s, x) => s + x, 0);
    if (!n) { ui.toast(this.app.t('logi.needNone'), 'info'); return 0; }
    for (const [k, q] of Object.entries(add)) ui.cart[k] = Math.min(99, (ui.cart[k] || 0) + q);
    ui.toast(this.app.t('logi.cartAdded', { n }), 'good'); this.app.audio?.play('ui_ok'); if (ui.mode === 'laptop') ui.renderLaptop();
    return n;
  }
  // ---------- Fach-Zustände (Pick-to-Light, leer, Suche, Wegweiser) ----------
  _scan() {
    const a = this.app, Z = a.zones; if (!Z || !a.eco) return;
    const fc = a.ui?.focusContract?.(), needs = this.openNeeds(fc && fc.status === 'open' ? fc.id : null);
    const exact = new Set(), raw = new Set();
    for (const l of needs) {
      exact.add(kindId(l.key, l.mods)); const k = kindOf(l.key);
      if (k.t === 'w') { if (l.mods.length) raw.add(l.key); raw.add('k:' + k.id); for (const m of l.mods) raw.add('m:' + m); }
    }
    const st = new Map(), info = new Map();
    for (const s of Z.slots()) {
      const its = Z.itemsIn(s), kinds = its.map(it => kindId(it.key, it.mods || []));
      info.set(s.id, { s, n: its.length, kinds });
      let x = null;
      if (this.find && kinds.includes(this.find.k)) x = 'find';
      else if (kinds.some(k => exact.has(k))) x = 'pick';
      else if (kinds.some(k => raw.has(k))) x = 'raw';
      else if (s.label && !its.length && s.kind !== 'xshelf') x = 'empty';
      if (x) st.set(s.id, x);
    }
    this.info = info; this.state = st; this.slotList = Z.slots();
    if ([...st.values()].some(x => x === 'pick' || x === 'raw')) a.firstTime?.('logiLights');
  }
  emptyLabeled() { return [...(this.info?.values() || [])].filter(x => x.s.label && !x.n && x.s.kind !== 'xshelf').map(x => x.s); }
  // Leuchtleiste je Fach (Vorderkante unten) + Fachlicht einfärben
  _bars() {
    const a = this.app, Z = a.zones, pulse = .65 + .35 * Math.sin(performance.now() / 260);
    for (const m of Object.values(this.mats)) m.opacity = .55 + .4 * pulse;
    const seen = new Set();
    for (const s of this.slotList || []) {
      let x = this.state.get(s.id); if (this.target?.id === s.id) x = this.target.why;
      let b = this.bars.get(s.id);
      if (!x) { if (b) b.visible = false; this._tint(s, null); continue; }
      if (!b) { b = new THREE.Mesh(this.barGeo, this.mats[x]); b.renderOrder = 2; a.scene.add(b); this.bars.set(s.id, b); }
      b.material = this.mats[x]; b.visible = true; seen.add(s.id);
      b.scale.set(s.area.w * .86, 1, 1); b.quaternion.copy(s.q);
      b.position.copy(s.p).addScaledVector(s.front, s.area.d / 2 + .035).addScaledVector(UP, .014);
      this._tint(s, x);
    }
    for (const [id, b] of this.bars) if (!seen.has(id) && b.visible) b.visible = false;
  }
  _tint(s, x) {
    if (x === 'empty') x = null;   // leer: nur die rote Leiste (neues Spiel hat viele Etiketten ohne Ware – das Licht bleibt warm)
    const mk = 'light_' + s.mark, L = (s.st.lights || []).find(l => l.userData.mark === mk); if (!L) return;
    L.userData.baseCol ||= L.color.clone();
    if (!x) { if (L.userData.tinted) { L.color.copy(L.userData.baseCol); L.userData.tinted = false; } return; }
    L.color.set(COL[x]).lerp(L.userData.baseCol, .35); L.userData.tinted = true;
  }
  // Suche aus dem Lager-Reiter: Fach mit dieser Ware zeigen
  show(k) {
    const a = this.app, ids = a.zones.findFor(...splitKind(k)), s = ids.length ? a.zones.slot(ids[0]) : null;
    if (!s) { a.ui.toast(a.t('logi.notFound'), 'bad'); return false; }
    this.find = { k, until: a.time + 120 }; this.t = 0;
    a.ui.toast(a.t('logi.shown', { where: this.slotName(s) }), 'good'); a.audio?.play('ui_ok'); return true;
  }
  // Ziel für Pfeil + Markierung: gesuchte Ware, sonst das Etikett-Fach für die Ware in der Hand
  _pickTarget() {
    const a = this.app, Z = a.zones, P = a.player, ia = a.interact;
    if (this.find && a.time > this.find.until) this.find = null;
    const near = list => list.filter(Boolean).sort((x, y) => x.p.distanceTo(P.pos) - y.p.distanceTo(P.pos))[0];
    if (this.find) { const s = near(Z.findFor(...splitKind(this.find.k)).map(id => Z.slot(id))); if (s) return { id: s.id, s, why: 'find' }; }
    const h = ia?.carry ? null : ia?.handKind?.();
    if (h) {
      const k = slotKind(h.key, h.mods || []), lab = Z.slots().filter(s => s.label === k);
      const room = lab.filter(s => pack(Z.itemsIn(s).map(x => x.key).concat(h.key), s.area).top <= s.area.h + .02);
      const s = near(room.length ? room : lab); if (s) return { id: s.id, s, why: 'sort' };
    }
    return null;
  }
  _dirHud() {
    const a = this.app, T = this.target, P = a.player, show = T && a.ui?.mode === 'play';
    const d = show ? Math.hypot(T.s.p.x - P.pos.x, T.s.p.z - P.pos.z) : 0;
    this.marker.visible = !!show && d > 1.2;
    if (!show || d < 2.2) { if (!this.dir.hidden) this.dir.hidden = true; if (show) this._markerAt(T.s); return; }
    this._markerAt(T.s);
    const ang = Math.atan2(-(T.s.p.x - P.pos.x), -(T.s.p.z - P.pos.z)) - P.yaw, deg = Math.round(-ang * 180 / Math.PI);
    const html = `<i style="transform:rotate(${deg}deg)">➤</i><span><b>${esc(a.t(T.why === 'find' ? 'logi.dir.find' : 'logi.dir.sort'))}</b>${esc(this.slotName(T.s))} · ${d.toFixed(0)} m</span>`;
    if (this.dir._h !== html) { this.dir._h = html; this.dir.innerHTML = html; this.dir.querySelector('i').style.transform = `rotate(${deg - 90}deg)`; }
    this.dir.className = 'h-dir ' + T.why; this.dir.hidden = false;
    if (T.why === 'sort') a.firstTime?.('logiGuide');
  }
  _markerAt(s) {
    const y = Math.sin(performance.now() / 300) * .05;
    this.marker.position.copy(s.p).addScaledVector(s.front, s.area.d / 2 + .25).addScaledVector(UP, s.area.h * .55 + .2 + y);
    this.arrow.material.color.set(COL[this.target?.why || 'find']);
  }
  // ---------- 5/6 Bau-Tafel über der Werkbank ----------
  _boards() {
    const a = this.app, S = a.stations; if (!S?.benches) return;
    S.benches.forEach((b, i) => {
      let B = this.boards[i];
      if (!B || B.st !== b.st) {
        if (B) B.mesh.parent?.remove(B.mesh);
        const cv = document.createElement('canvas'); cv.width = 1024; cv.height = 694; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;   // Aufteilung wie 768 × 520 (drawBoard skaliert), feinere Schrift
        const mesh = new THREE.Mesh(new THREE.PlaneGeometry(BOARD.w, BOARD.h), new THREE.MeshStandardMaterial({ map: tex, roughness: .6, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: .55 }));
        const frame = new THREE.Mesh(new THREE.BoxGeometry(BOARD.w + .03, BOARD.h + .03, .018), new THREE.MeshStandardMaterial({ color: '#1b1d20', roughness: .5, metalness: .4 })); frame.position.z = -.011; mesh.add(frame);
        const hz = b.st.marks.m_hang_0?.p?.z ?? -.385; mesh.position.set(0, BOARD.y, hz + .045); b.st.obj.add(mesh);
        B = this.boards[i] = { st: b.st, mesh, cv, tex, sig: '' };
      }
      const v = this.benchView(b, i), sig = JSON.stringify(v) + getLang();
      if (sig !== B.sig) { B.sig = sig; drawBoard(B.cv, v, a.t); B.tex.needsUpdate = true; }
    });
  }
  // was die Tafel zeigt: aktives Tablett, Fächer, Schale, Auftrag je Tablett, Fehlendes
  benchView(b, i) {
    const a = this.app, t = a.t, S = a.stations, needs = this.openNeeds(), used = new Map();
    const forOrder = wid => { const l = needs.find(x => x.key === 'w:' + wid && (used.get(x) || 0) < x.qty); if (!l) return null; used.set(l, (used.get(l) || 0) + 1); return l.cid; };
    const rows = [];
    const cur = b.asm ? b.asm.wid : b.cur && !b.cur.used ? b.cur.wid : null;
    if (cur) rows.push({ n: WEAPONS[cur]?.name || cur, c: forOrder(cur), on: true, st: b.asm ? 'asm' : 'ready' });
    for (const it of b.bays || []) if (it) { const wid = it.key.slice(2); rows.push({ n: WEAPONS[wid]?.name || wid, c: forOrder(wid) }); }
    const mods = (b.mt || []).filter(Boolean).map(it => t('mod.' + it.key.slice(2)));
    const sf = this.shortfall(true), miss = Object.entries(sf).slice(0, 4).map(([k, n]) => `${n}× ${itemName(t, { key: k, mods: [] })}`);
    return { title: t('logi.board', { n: i + 1 }), rows, mods, miss, more: Math.max(0, Object.keys(sf).length - 4), hung: S.hung?.(b)?.length || 0, cap: (b.st.marks && Object.keys(b.st.marks).filter(n => n.startsWith('m_hang_')).length) || 6,
      lbl: { now: t('logi.b.now'), next: t('logi.b.next'), stock: t('logi.b.stock'), order: t('logi.b.order'), tray: t('logi.b.tray'), none: t('logi.b.none'), miss: t('logi.b.miss'), ok: t('logi.b.ok'), wall: t('logi.b.wall'), e: t('logi.b.e'), asm: t('logi.b.asm') } };
  }
  _boardAt(ia) {
    const p = ia?.target?.point; if (!p) return null;
    for (const B of this.boards) { if (!B?.mesh) continue; const l = B.mesh.worldToLocal(_v.copy(p)); if (Math.abs(l.x) < BOARD.w / 2 + .02 && Math.abs(l.y) < BOARD.h / 2 + .02 && Math.abs(l.z) < .1) return B; }
    return null;
  }
  _boardUse(ia) { if (ia.carry || !this._boardAt(ia)) return false; this.toCart(); return true; }
  _boardPrompt(ia, P) { if (ia.carry || !this._boardAt(ia)) return false; this.app.firstTime?.('logiBoard'); P.title = this.app.t('logi.boardT'); P.sub = this.app.t('logi.boardS'); P.keys.push(['E', this.app.t('logi.key.cart')]); return true; }
  // ---------- 7 Direkt in die Kiste ----------
  // stations.finishKit fragt hier: passende offene Kiste? → Waffe hineinlegen, true
  directPack(it) {
    const a = this.app; if (!a.eco?.has('directpack') || a.coop?.guest) return false;
    const k = kindId(it.key, it.mods || []), bench = a.stations.benches[0]?.st.obj.position || a.player.pos;
    const cands = a.cases.all().filter(C => C.state === 'world' && !C.sealed && !C.carried && a.cases.status(C).rem.some(l => kindId(l.key, l.mods) === k));
    const C = cands.sort((x, y) => x.obj.position.distanceTo(bench) - y.obj.position.distanceTo(bench))[0]; if (!C) return false;
    const I = a.cases.inner(C); a.items.free(it, I.c.clone(), C.obj.quaternion.clone());
    a.cases._lay(C, a.cases.itemsIn(C).filter(x => x !== it).concat(it));
    a.ui?.toast(a.t('logi.direct', { n: String(C.cid).padStart(3, '0') }), 'good'); a.events?.('directPack', { cid: C.cid, key: it.key });
    return true;
  }
  // ---------- 8 Lieferschein an der Kiste ----------
  _sheets() {
    const a = this.app, live = new Set();
    for (const C of a.cases.all()) {
      if (C.state !== 'world' && C.state !== 'truck') continue; live.add(C.id);
      let S = this.sheets.get(C.id);
      if (!S || S.obj !== C.obj) {
        const cv = document.createElement('canvas'); cv.width = 512; cv.height = 392; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
        const mesh = new THREE.Mesh(new THREE.PlaneGeometry(SHEET.w, SHEET.h), new THREE.MeshStandardMaterial({ map: tex, roughness: .9, emissive: '#ffffff', emissiveMap: tex, emissiveIntensity: .12, polygonOffset: true, polygonOffsetFactor: -2, side: THREE.FrontSide }));
        this._onLid(C, mesh);
        S = { obj: C.obj, mesh, cv, tex, sig: '' }; this.sheets.set(C.id, S);
      }
      if (C.state === 'world' && C.open > .8 && C.obj.position.distanceTo(a.player.pos) < 2.6) a.firstTime?.('logiSheet');
      const v = this.sheetView(C), sig = JSON.stringify(v);
      if (sig !== S.sig) { S.sig = sig; drawSheet(S.cv, v); S.tex.needsUpdate = true; }
    }
    for (const [id, S] of this.sheets) if (!live.has(id)) { S.mesh.parent?.remove(S.mesh); S.mesh.material.map.dispose(); S.mesh.material.dispose(); this.sheets.delete(id); }
  }
  // Platz innen am Deckel: Strahl von unten (Deckel-Koordinaten) auf die Innenfläche; ohne Deckel vorn links am Kistenkörper
  _onLid(C, mesh) {
    const L = C.lid;
    if (!L) { const lm = this.app.cases._template().marks.m_label; mesh.scale.setScalar(.55); mesh.position.set(-.43, lm ? lm.p.y : .27, (lm ? lm.p.z : .37) + .005); C.obj.add(mesh); return; }
    C.obj.updateMatrixWorld(true);
    const bb = new THREE.Box3(); for (const m of L.children) { m.geometry.boundingBox || m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrix)); }
    const c = bb.getCenter(new THREE.Vector3()), o = new THREE.Vector3(c.x, bb.min.y - .05, c.z).applyMatrix4(L.matrixWorld), d = UP.clone().transformDirection(L.matrixWorld);
    const hit = new THREE.Raycaster(o, d, 0, bb.max.y - bb.min.y + .1).intersectObjects(L.children, false)[0];
    const y = hit ? L.worldToLocal(hit.point.clone()).y : bb.min.y + .01;
    mesh.position.set(c.x, y - .004, c.z); mesh.rotation.set(Math.PI / 2, 0, 0); L.add(mesh);   // Vorderseite zeigt nach unten (zu) bzw. nach vorn (offen)
  }
  clearSheets() { for (const S of this.sheets.values()) { S.mesh.parent?.remove(S.mesh); } this.sheets.clear(); }
  sheetView(C) {
    const a = this.app, t = a.t, c = a.eco.contract(C.cid); if (!c) return { gone: 1 };
    const st = C.sealed ? null : a.cases.status(C), where = new Map();
    const loc = l => {
      const k = kindId(l.key, l.mods);
      if (!where.has(k)) {
        const ids = a.zones.findFor(l.key, l.mods), s = ids.map(id => a.zones.slot(id)).find(x => x && x.kind !== 'xshelf');
        let w = s ? this.shortSlot(s) : null;
        if (!w && l.key.startsWith('w:')) { const raw = a.zones.findFor('k:' + l.key.slice(2)), rs = raw.length ? a.zones.slot(raw[0]) : null; if (rs) w = t('logi.s.kit') + ' ' + this.shortSlot(rs); }
        if (!w && a.stations.benches.some(b => a.stations.hung?.(b)?.some(x => kindId(x.key, x.mods || []) === k))) w = t('logi.b.wall');
        where.set(k, w);
      }
      return where.get(k);
    };
    const lines = c.lines.map(l => {
      const left = C.sealed ? 0 : (st.rem.find(r => kindId(r.key, r.mods) === kindId(l.key, l.mods))?.qty || 0);
      return { n: lineName(t, l), have: l.qty - left, q: l.qty, w: left ? loc(l) || t('logi.s.none') : '', miss: left > 0 && !loc(l) };
    });
    const who = c.who && a.coop?.active ? { n: c.who, col: a.coop.colorOf(c.who) } : null;
    return { id: String(C.cid).padStart(3, '0'), client: t('client.' + c.client), who, lines: lines.slice(0, 7), more: Math.max(0, lines.length - 7), sealed: C.sealed, done: !!st?.done, extra: (st?.extra || []).length,
      lbl: { head: t('logi.s.head'), done: t('logi.s.done'), sealed: t('logi.s.sealed'), extra: t('logi.s.extra') } };
  }
  // ---------- 9 Lkw-Ladeplan ----------
  _trucks() {
    const a = this.app, S = a.stations, eco = a.eco, P = a.player, I = a.interact;
    const cap = eco.truckCap(), carrying = !!I?.carry || !!a.vehicles?.drive;
    (S.trucks || []).forEach((T, i) => {
      if (!T?.obj) return;
      const tr = eco.S.trucks?.[T.i], dock = tr?.status === 'dock' && T.obj.visible !== false;
      T.obj.updateMatrixWorld(true);
      const near = dock && (carrying || T.obj.position.distanceTo(P.pos) < 16);
      const beds = Object.entries(T.marks || {}).filter(([n]) => n.startsWith('bed_')).sort((x, y) => +x[0].split('_')[1] - +y[0].split('_')[1]).slice(0, cap);
      const G = this.ghosts[i] ||= [];
      beds.forEach(([nm, m], j) => {
        let g = G[j];
        if (!g) { g = this._ghostCase(); G[j] = g; }
        if (g.parent !== T.obj) { T.obj.add(g); g.userData.y = null; }
        if (g.userData.y == null) g.userData.y = this._bedY(T, m.p);
        const wp = _w.copy(m.p).applyMatrix4(T.obj.matrixWorld), busy = a.cases.all().some(C => C.state === 'world' && Math.hypot(C.obj.position.x - wp.x, C.obj.position.z - wp.z) < .6);
        g.position.set(m.p.x, g.userData.y + .01, m.p.z); g.visible = near && !busy;
        const k = .5 + .5 * Math.sin(performance.now() / 380 + j); g.userData.box.material.opacity = .1 + .12 * k; g.userData.edge.material.opacity = .55 + .45 * k;
      });
      for (let j = beds.length; j < G.length; j++) if (G[j]) G[j].visible = false;
      // Ladung + Countdown über dem Heck
      let tag = this.truckTags[i];
      if (!tag) { const cv = document.createElement('canvas'); cv.width = 384; cv.height = 128; const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: true, toneMapped: false })); sp.scale.set(1.3, .43, 1); sp.userData.logi = 1; tag = this.truckTags[i] = { sp, cv, tex, sig: '' }; }
      if (tag.sp.parent !== T.obj) T.obj.add(tag.sp);
      const bb = beds.length ? beds.reduce((s, [, m]) => s.add(m.p), new THREE.Vector3()).multiplyScalar(1 / beds.length) : new THREE.Vector3(-1.5, 1.2, 0);
      tag.sp.position.set(bb.x, bb.y + 1.35, bb.z); tag.sp.visible = near;
      if (near) {
        const on = S.casesOnBed(T).filter(C => C.sealed).length, w = a.automation?.sw?.wait?.[T.i];
        const auto = eco.ruleActive?.('autoDispatch') && w != null && on > 0 ? Math.max(0, Math.ceil(eco.S.rules.autoDispatch.wait - (a.time - w))) : null;
        const v = { on, cap, auto: auto != null && on < cap ? auto : null, full: on >= cap };
        const sig = JSON.stringify(v) + getLang();
        if (sig !== tag.sig) { tag.sig = sig; drawTag(tag.cv, v, a.t); tag.tex.needsUpdate = true; }
      }
    });
  }
  // Geister-Kiste: durchsichtiger Körper + gelbe Kanten in Kistengröße (aus jedem Blickwinkel sichtbar, auch flach vom Dock aus)
  _ghostCase() {
    const T = this.app.cases._template(), sz = T.size || new THREE.Vector3(1.25, .52, .75), g = new THREE.Group(); g.userData.logi = 1;
    const geo = new THREE.BoxGeometry(sz.x * .98, sz.y * .9, sz.z * .98); geo.translate(0, sz.y * .45, 0);
    const box = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: '#ffbf28', transparent: true, opacity: .15, depthWrite: false, toneMapped: false })); box.userData.logi = 1; box.renderOrder = 3;
    const edge = new THREE.LineSegments(new THREE.EdgesGeometry(geo), new THREE.LineBasicMaterial({ color: '#ffcf4a', transparent: true, opacity: .9, toneMapped: false })); edge.userData.logi = 1; edge.renderOrder = 4;
    g.add(box, edge); g.userData.box = box; g.userData.edge = edge; return g;
  }
  // Höhe der Ladefläche über einer bed_-Marke (Strahl von oben auf die Lkw-Teile; Marke kann unter den Bohlen liegen)
  _bedY(T, p) {
    const meshes = []; T.obj.traverse(o => { if (o.isMesh && !o.userData.logi) meshes.push(o); });
    const o = p.clone().add(_v.set(0, 2.5, 0)).applyMatrix4(T.obj.matrixWorld), hit = new THREE.Raycaster(o, _w.set(0, -1, 0), 0, 4).intersectObjects(meshes, false)[0];
    return hit ? T.obj.worldToLocal(hit.point.clone()).y : p.y;
  }
  // ---------- pro Bild ----------
  update(dt) {
    const a = this.app; if (!a.zones || !a.eco) return;
    if ((this.t -= dt) <= 0) { this.t = .5; this._scan(); }
    if ((this.tgtT = (this.tgtT || 0) - dt) <= 0 || this.t === .5) { this.tgtT = .25; this.target = this._pickTarget(); }
    this._bars(); this._dirHud();
    if ((this.boardT -= dt) <= 0) { this.boardT = .6; this._boards(); }
    if ((this.sheetT -= dt) <= 0) { this.sheetT = .45; this._sheets(); }
    this._trucks();
  }
  frame() { if (this.app.ui?.mode !== 'play' && this.dir && !this.dir.hidden) this.dir.hidden = true; }
  clear() { this.find = null; this.clearSheets(); }
  // ---------- 1/4 Lager-Reiter ----------
  stockRows() {
    const a = this.app, t = a.t, Z = a.zones, rows = new Map(), info = this.info || new Map();
    if (!this.info) this._scan();
    for (const x of (this.info || info).values()) {
      for (const k of new Set(x.kinds)) { const r = rows.get(k) || rows.set(k, { k, n: 0, at: [] }).get(k); r.n += x.kinds.filter(y => y === k).length; r.at.push(x.s); }
      if (x.s.label && !rows.has(x.s.label)) rows.set(x.s.label, { k: x.s.label, n: 0, at: [] });
      if (x.s.label) (rows.get(x.s.label).lab ||= []).push(x.s);
    }
    for (const s of a.woodcrate?.slots?.() || []) for (const it of Z.itemsIn(s)) { const k = kindId(it.key, it.mods || []); const r = rows.get(k) || rows.set(k, { k, n: 0, at: [] }).get(k); r.n++; if (!r.at.includes(s)) r.at.push(s); }
    const name = k => itemName(t, { key: k.split('|')[0], mods: k.includes('|') ? k.split('|')[1].split(',') : [] });
    return [...rows.values()].map(r => ({ ...r, name: name(r.k) })).sort((x, y) => x.name.localeCompare(y.name));
  }
  renderTab() {
    const a = this.app, t = a.t, Z = a.zones, slots = Z.slots().filter(s => s.kind !== 'xshelf');
    if (!this.info) this._scan();
    const used = slots.filter(s => this.info.get(s.id)?.n).length, empty = this.emptyLabeled(), sf = this.shortfall(true), nNeed = Object.values(sf).reduce((s, x) => s + x, 0);
    const sw = a.eco.has('sw_reorder');
    return `<div class="st-top">
        <div class="st-kpi"><small>${esc(t('logi.k.slots'))}</small><b>${used} / ${slots.length}</b></div>
        <div class="st-kpi ${empty.length ? 'bad' : ''}"><small>${esc(t('logi.k.empty'))}</small><b>${empty.length}</b></div>
        <div class="st-kpi"><small>${esc(t('logi.k.need'))}</small><b>${nNeed}</b></div>
        <button class="btn hz sm" data-act="logiNeed" ${nNeed ? '' : 'disabled'}>${esc(t('logi.key.cart'))}</button>
        <input type="search" id="stQ" placeholder="${esc(t('logi.search'))}" value="${esc(this.q)}" autocomplete="off"></div>
      <p class="pg-note">${esc(t('logi.note'))} ${esc(t(sw ? 'logi.minOn' : 'logi.minOff'))}</p>
      <div class="st-list">${this.listHtml()}</div>`;
  }
  listHtml() {
    const a = this.app, t = a.t, eco = a.eco, R = eco.rules().reorder, sw = eco.has('sw_reorder'), q = this.q.trim().toLowerCase();
    const rows = this.stockRows().filter(r => !q || r.name.toLowerCase().includes(q));
    if (!rows.length) return `<p class="pg-note">${esc(t('logi.empty'))}</p>`;
    const I = a.icons; I?.warm(rows.map(r => r.k), () => { if (a.ui.mode === 'laptop' && a.ui.tab === 'stock') { const L = document.querySelector('#laptop .st-list'); if (L) { L.innerHTML = this.listHtml(); padDom(L); } } });
    return `<table class="st-tbl"><thead><tr><th></th><th>${esc(t('logi.th.item'))}</th><th>${esc(t('logi.th.n'))}</th><th>${esc(t('logi.th.where'))}</th><th>${esc(t('logi.th.min'))}</th><th></th></tr></thead><tbody>${rows.map(r => {
      const img = I?.cv.has(r.k) ? I.get(r.k) : '', buyKey = !r.k.includes('|') && kindOf(r.k).buyable && eco.unlocked(r.k) ? r.k : null, min = buyKey ? R[buyKey] || 0 : 0;
      const where = r.at.slice(0, 3).map(s => `<span class="st-at">${esc(this.shortSlot(s))}</span>`).join('') + (r.at.length > 3 ? `<span class="st-at">+${r.at.length - 3}</span>` : '');
      const lab = (r.lab || []).filter(s => !r.at.includes(s)).map(s => `<span class="st-at lab">${esc(this.shortSlot(s))}</span>`).join('');
      const minC = !buyKey ? '<span class="dim">–</span>' : `<span class="st-min${sw ? '' : ' off'}"><button class="btn ghost xs" data-act="logiMin" data-k="${buyKey}" data-n="-1" ${min ? '' : 'disabled'}>−</button><b>${min || '–'}</b><button class="btn ghost xs" data-act="logiMin" data-k="${buyKey}" data-n="1">+</button></span>`;
      const low = buyKey && min && r.n < min;
      return `<tr class="${r.n ? '' : 'zero'}${low ? ' low' : ''}"><td>${img ? `<img src="${img}" alt="">` : ''}</td><td><b>${esc(r.name)}</b></td><td class="num">${r.n}</td><td>${where}${lab}${!r.at.length && !lab ? '<span class="dim">–</span>' : ''}</td><td>${minC}</td>
        <td>${r.n ? `<button class="btn ghost sm" data-act="logiFind" data-k="${esc(r.k)}">${esc(t('logi.key.show'))}</button>` : ''}</td></tr>`;
    }).join('')}</tbody></table>`;
  }
}
// 'w:kestrel|reddot,comp' → ['w:kestrel', ['reddot','comp']]
function splitKind(k) { const [key, m] = String(k).split('|'); return [key, m ? m.split(',') : []]; }

// ---------- Zeichnen ----------
function arrowTex() {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.strokeStyle = 'rgba(0,0,0,.55)'; g.lineWidth = 8; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(64, 118); g.lineTo(14, 52); g.lineTo(44, 52); g.lineTo(44, 10); g.lineTo(84, 10); g.lineTo(84, 52); g.lineTo(114, 52); g.closePath(); g.stroke(); g.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
function drawTag(cv, v, t) {
  const g = cv.getContext('2d'); g.clearRect(0, 0, 384, 128);
  g.fillStyle = 'rgba(16,18,20,.86)'; rr(g, 4, 4, 376, 120, 14); g.fill();
  g.fillStyle = v.full ? '#3ee06a' : '#e7b21e'; g.fillRect(4, 4, 12, 120);
  g.fillStyle = '#f2efe6'; g.textBaseline = 'middle'; g.textAlign = 'center';
  g.font = 'bold 56px "Black Ops One", Impact, sans-serif'; g.fillText(`${v.on} / ${v.cap}`, 196, v.auto != null || v.full ? 48 : 64);
  g.font = '600 30px "Barlow Condensed", Arial Narrow, sans-serif'; g.fillStyle = '#c9c4b6';
  if (v.full) g.fillText(t('logi.t.full'), 196, 100);
  else if (v.auto != null) g.fillText(t('logi.t.auto', { s: `${Math.floor(v.auto / 60)}:${String(v.auto % 60).padStart(2, '0')}` }), 196, 100);
}
function drawBoard(cv, v, t) {
  const g = cv.getContext('2d'), W = 640, H = 434;   // Zeichenfläche 640 × 434 auf 1024 × 694 skaliert: Schrift 1,2× größer als vorher (768er Fläche) – aus 2–3 m lesbar (Leon 06.12.2026)
  g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0);
  g.fillStyle = '#16181b'; g.fillRect(0, 0, W, H);
  g.fillStyle = '#e7b21e'; g.fillRect(0, 0, W, 58);
  g.fillStyle = '#16181b'; g.font = '700 38px "Black Ops One", Impact, sans-serif'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText(v.title.toUpperCase(), 18, 31);
  g.textAlign = 'right'; g.font = '600 28px "Barlow Condensed", Arial Narrow, sans-serif'; g.fillText(`${v.lbl.wall} ${v.hung}/${v.cap}`, W - 16, 31);
  let y = 94; g.textAlign = 'left';
  if (!v.rows.length) { g.fillStyle = '#8a8f96'; g.font = '600 32px "Barlow Condensed", sans-serif'; g.fillText(v.lbl.none, 20, y); y += 44; }
  v.rows.slice(0, 4).forEach((r, i) => {
    const on = i === 0 && r.on;
    g.fillStyle = on ? 'rgba(231,178,30,.16)' : 'rgba(255,255,255,.04)'; g.fillRect(12, y - 23, W - 24, 44);
    g.fillStyle = on ? '#e7b21e' : '#8a8f96'; g.font = '700 26px "Barlow Condensed", sans-serif'; g.fillText(on ? (r.st === 'asm' ? v.lbl.asm : v.lbl.now) : `${v.lbl.tray} ${i + (v.rows[0]?.on ? 0 : 1)}`, 22, y);
    g.fillStyle = '#f2efe6'; g.font = '700 32px "Barlow Condensed", sans-serif'; g.fillText(fit(g, r.n, 250), 150, y);
    g.textAlign = 'right'; g.fillStyle = r.c != null ? '#3ee06a' : '#9aa1a8'; g.font = '600 28px "Barlow Condensed", sans-serif';
    g.fillText(r.c != null ? `${v.lbl.order} #${String(r.c).padStart(3, '0')}` : v.lbl.stock, W - 22, y); g.textAlign = 'left';
    y += 48;
  });
  y += 2; g.fillStyle = '#2b2f34'; g.fillRect(12, y - 26, W - 24, 2);
  g.fillStyle = '#9aa1a8'; g.font = '600 30px "Barlow Condensed", sans-serif';
  g.fillText(fit(g, `${t('logi.b.mods')}: ${v.mods.length ? v.mods.join(', ') : '–'}`, W - 40), 20, y + 6); y += 46;
  g.fillStyle = v.miss.length ? '#ffb22e' : '#3ee06a'; g.font = '700 32px "Barlow Condensed", sans-serif';
  g.fillText(v.miss.length ? v.lbl.miss + (v.more ? ` (+${v.more})` : '') : v.lbl.ok, 20, y); y += 38;
  g.font = '600 30px "Barlow Condensed", sans-serif'; g.fillStyle = '#f2efe6';
  for (const m of v.miss) { if (y > H - 56) break; g.fillText(fit(g, '• ' + m, W - 40), 26, y); y += 34; }
  if (v.miss.length) { g.fillStyle = '#e7b21e'; g.font = '700 28px "Barlow Condensed", sans-serif'; g.fillText(v.lbl.e, 20, H - 22); }
}
function drawSheet(cv, v) {
  const g = cv.getContext('2d'), W = cv.width, H = cv.height;
  g.fillStyle = '#f4efe1'; g.fillRect(0, 0, W, H); g.strokeStyle = '#2a2a2a'; g.lineWidth = 5; g.strokeRect(5, 5, W - 10, H - 10);
  if (v.gone) return;
  g.fillStyle = '#1e1e1e'; g.textBaseline = 'middle'; g.textAlign = 'left';
  g.font = '700 34px "Black Ops One", Impact, sans-serif'; g.fillText(`${v.lbl.head} #${v.id}`, 20, 34);
  g.textAlign = 'right'; g.font = '600 24px "Barlow Condensed", sans-serif';
  if (v.who) { g.fillStyle = v.who.col; g.fillRect(9, 9, W - 18, 8); g.font = '700 26px "Barlow Condensed", sans-serif'; g.fillText(fit(g, '→ ' + v.who.n, 190), W - 20, 36); g.fillStyle = '#1e1e1e'; }   // Koop: zugewiesen
  else g.fillText(fit(g, v.client, 190), W - 20, 34);
  g.textAlign = 'left';
  g.fillRect(16, 56, W - 32, 3);
  let y = 86;
  for (const l of v.lines) {
    const ok = l.have >= l.q;
    g.fillStyle = ok ? '#2f8a3a' : '#1e1e1e'; g.font = '700 26px "Barlow Condensed", sans-serif';
    g.fillText(ok ? '✓' : `${l.have}/${l.q}`, 20, y);
    g.fillStyle = ok ? '#6b6b6b' : '#1e1e1e'; g.fillText(fit(g, l.n, l.w ? 230 : 400), 82, y);
    if (l.w) { g.textAlign = 'right'; g.fillStyle = l.miss ? '#c2321f' : '#2f5d8a'; g.font = '700 23px "Barlow Condensed", sans-serif'; g.fillText(fit(g, l.w, 170), W - 18, y); g.textAlign = 'left'; }
    y += 38;
  }
  if (v.more) { g.fillStyle = '#6b6b6b'; g.font = '600 22px "Barlow Condensed", sans-serif'; g.fillText(`+${v.more}`, 82, y); y += 30; }
  const foot = v.sealed ? v.lbl.sealed : v.extra ? v.lbl.extra : v.done ? v.lbl.done : '';
  if (foot) { g.fillStyle = v.extra && !v.sealed ? '#c2321f' : '#2f8a3a'; g.font = '700 26px "Black Ops One", Impact, sans-serif'; g.fillText(fit(g, foot, W - 40), 20, H - 30); }
}
function fit(g, s, w) { s = String(s); if (g.measureText(s).width <= w) return s; while (s.length > 1 && g.measureText(s + '…').width > w) s = s.slice(0, -1); return s + '…'; }
function rr(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

const CSS = `
#hud .h-dir { position: absolute; left: 50%; bottom: 150px; transform: translateX(-50%); display: flex; align-items: center; gap: 12px; padding: 8px 16px 8px 10px;
  background: rgba(16,18,20,.82); border-left: 4px solid #33d6ff; color: #ebe7dc; font: 600 16px/1.2 "Barlow Condensed", system-ui, sans-serif; pointer-events: none; white-space: nowrap; }
#hud .h-dir i { display: grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; background: #33d6ff; color: #101214; font-style: normal; font-size: 18px; transition: transform .12s linear; }
#hud .h-dir span b { display: block; font-size: 12px; letter-spacing: .12em; text-transform: uppercase; color: #33d6ff; }
#hud .h-dir[hidden] { display: none; }
.lt-body.tab-stock .st-top { display: flex; gap: 10px; align-items: stretch; margin-bottom: 8px; }
.lt-body.tab-stock .st-kpi { padding: 6px 14px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.08); min-width: 110px; }
.lt-body.tab-stock .st-kpi small { display: block; font-size: 11px; letter-spacing: .1em; text-transform: uppercase; opacity: .7; }
.lt-body.tab-stock .st-kpi b { font-size: 22px; } .lt-body.tab-stock .st-kpi.bad b { color: #ff6a55; }
.lt-body.tab-stock .st-top .btn { align-self: center; }
.lt-body.tab-stock #stQ { margin-left: auto; min-width: 220px; align-self: center; padding: 8px 12px; background: rgba(0,0,0,.35); border: 1px solid rgba(255,255,255,.15); color: inherit; font: inherit; }
.lt-body.tab-stock .st-tbl { width: 100%; border-collapse: collapse; font-size: 15px; }
.lt-body.tab-stock .st-tbl th { text-align: left; font-size: 11px; letter-spacing: .1em; text-transform: uppercase; opacity: .6; padding: 4px 6px; }
.lt-body.tab-stock .st-tbl td { padding: 4px 6px; border-top: 1px solid rgba(255,255,255,.06); vertical-align: middle; }
.lt-body.tab-stock .st-tbl img { width: 42px; height: 42px; object-fit: contain; display: block; }
.lt-body.tab-stock .st-tbl td.num { font-weight: 700; font-size: 18px; }
.lt-body.tab-stock .st-tbl tr.zero td { opacity: .55; } .lt-body.tab-stock .st-tbl tr.low td.num { color: #ffb22e; }
.lt-body.tab-stock .st-at { display: inline-block; margin: 1px 4px 1px 0; padding: 1px 6px; background: rgba(51,214,255,.12); border: 1px solid rgba(51,214,255,.3); font-size: 13px; }
.lt-body.tab-stock .st-at.lab { background: rgba(255,75,58,.12); border-color: rgba(255,75,58,.35); }
.lt-body.tab-stock .st-min { display: inline-flex; align-items: center; gap: 6px; } .lt-body.tab-stock .st-min.off { opacity: .5; }
.lt-body.tab-stock .st-min b { min-width: 24px; text-align: center; } .lt-body.tab-stock .btn.xs { padding: 0 8px; min-height: 24px; }
.lt-body.tab-stock .dim { opacity: .4; }
`;
