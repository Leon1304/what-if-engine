// Verdrahtung: Startbild, Sitzung (allein/Host/Gast), Szene und Oberfläche
import * as X from './sim.js';
import { Scene } from './scene.js';
import { LIB, loadFile } from './assets.js';
import { auto } from './grid.js';
import { UI } from './ui.js';
import { Session, store, makeId } from './session.js';
import { cleanCode } from './net.js';
import { t, setLang, getLang } from './lang.js';
import * as Snd from './audio.js';
const q = new URLSearchParams(location.search), local = q.get('net') === 'local', $ = id => document.getElementById(id);
setLang(store.get('lang') || (/^de/i.test(navigator.language) ? 'de' : 'en')); Snd.setOn(store.get('sound', 1) !== 0);

const app = {
  X, S: null, ses: null, scene: null, invite: cleanCode(q.get('v')).length === 5 ? cleanCode(q.get('v')) : null,
  me: (() => { const m = (local && q.get('me') ? null : store.get('me')) || {}; return { id: X.okId(m.id) ? m.id : makeId(), name: X.cleanName(m.name) || (getLang() === 'de' ? 'Gast ' : 'Guest ') + (10 + Math.floor(Math.random() * 90)), role: X.ROLES.includes(m.role) ? m.role : 'harvest', color: X.COLORS.includes(m.color) ? m.color : X.COLORS[Math.floor(Math.random() * 6)] }; })(),
  saveMe() { if (!(local && q.get('me'))) store.set('me', { ...this.me, id: this.me.own || this.me.id, own: undefined }); },
  lang(l) { setLang(l); store.set('lang', l); },
  link() { return location.origin + location.pathname + '?v=' + this.S.code + (local ? '&net=local' : ''); },
  _ses() {
    Snd.unlock(); this.saveMe(); this.ses?.leave(); let s; const mine = f => (...a) => { if (this.ses === s) f(...a); };      // Rückrufe einer alten Sitzung verfallen
    s = this.ses = new Session(this.me, { state: mine(S => this.state(S)), fx: mine(f => { this.ui.fx(f); this.scene?.fx(f); }), status: mine((k, v) => this.status(k, v)), report: mine(r => this.ui.report(r)), closed: mine(why => { this.quit(t('net.' + why)); }) }, local); return s;
  },
  found() { const s = this._ses(); s.found(); },
  resume(code) { const S = X.load(store.get('v.' + code)); if (S) this._ses().resume(S); },
  join(code) { const s = this._ses(); this.S = null; s.join(code); },
  status(k, v) { if (this.S && $('menu').hidden) { if (k !== 'net.opening' && k !== 'net.joining' && this.lastSt !== k) this.ui.toast(t(k, v)); this.lastSt = k; this.ui.key = ''; } else if (k !== 'net.open' && k !== 'net.opening') this.ui.waiting(k, v); },
  state(S) {
    const first = !this.S || this.S.code !== S.code; this.S = S;
    if (this.scene && !LIB['plaza_' + S.age] && (first || !$('menu').hidden)) { if (this.wait !== S.age) { this.wait = S.age; this.ui.waiting('menu.loading'); this.scene.load(S.age).then(() => { this.wait = null; if (this.S && this.ses) this.state(this.S); }, () => { this.wait = null; this.quit(t('load.fail')); }); } return; }      // Modelle dieses Zeitalters fehlen noch
    this.scene?.sync(S, this.me.id); if (first || !$('menu').hidden) { this.ui.start(); this.scene?.home(); if (S.time < 2 && S.run === 1) this.ui.banner(t('age.0'), t('age.in.0')); } else this.ui.update();
  },
  act(a, b) { const r = this.ses?.act(a); if (r && !r.ok) { this.ui.nope(b); const k = 'why.' + r.why; if (['full', 'nofree', 'raid', 'unpaid', 'net', 'poor', 'land', 'noroad'].includes(r.why)) this.ui.toast(t(k)); } this.ui.update(); return r; },
  quit(msg) { this.ses?.leave(); this.ses = null; this.S = null; this.lastSt = ''; this.ui.rep = null; this.ui.endPlace(); this.ui.select(null); $('modal').hidden = true; this.ui.modalK = ''; document.documentElement.dataset.age = 0; this.demo(); this.ui.menu(msg); },
  // Hintergrund im Startbild: ein belebtes Tal
  demo() {
    const sc = this.scene, a = this.demoAge ?? 1; if (!sc?.ready || !LIB['plaza_' + a]) return; let r = 11; const rnd = () => (r = r * 16807 % 2147483647) / 2147483647, S = X.create('DEMQQ', Date.now(), [], this.demoRun = (this.demoRun || 0) + 1, rnd); S.age = a; S.paths = ['trade', 'lore'].slice(0, a); S.land = [0, 1, 2, 3, 4, 5];
    for (const b of ['home', 'food', 'wood', 'stone', 'store', 'know', 'home', 'home', 'saw', 'tower', 'home', 'arms', 'mill', 'bakery', 'mine', 'smith', 'home', 'home', 'store', 'tower', 'home']) { if (!X.canBuild(S, b)) continue; const p = auto(S, b, rnd); if (p) S.b.push({ id: S.bid++, ...p, l: 1 + Math.floor(rnd() * 3), v: Math.floor(rnd() * 12), hp: 1e9, d: 0 }); }
    for (let i = 0; i < [16, 42, 70][a]; i++) S.folk.push({ i: S.uid++, j: '' }); S.land = [0, 1, 2, 3, 4, 5]; for (const r of X.goods(S)) S.res[r] = [300, 3000, 20000][a]; for (const b of S.b) if (b.t !== 'home' && X.SITE[b.t].job && b.t !== 'know') b.o = X.loadSize(S, b.t) * (1 + (b.id % 4)); S.mon = { stage: X.MON[a].stages.length - 1, paid: true, work: 9999, done: true }; S.fire = 90; const p = X.join(S, 'demodemo', this.me); X.act(S, 'demodemo', { t: 'auto', on: true }); p.on = false; sc.stopPlace(); sc.sync(S, ''); const w = innerWidth > 820; sc.zoom = w ? 2.1 : 2.6; sc.tx = w ? -7.5 : -1.5; sc.tz = w ? .8 : 5.5; sc.fly = null; sc._camera();
  },
};
window.__ev = app; app.ui = new UI(app); app.ui.waiting('menu.loading');
try { app.scene = new Scene($('c'), { node: n => app.ui.tapNode(n), build: id => app.ui.tapBuild(id), folk: i => app.ui.select({ k: 'f', i }), land: s => app.ui.select({ k: 's', s }), road: () => app.ui._roadBar(), ground: () => app.ui.select(null), ghost: () => app.ui._placeBar(), place: () => app.ui.confirm() }); } catch (e) { console.warn(e); app.ui.waiting('gpu'); }
if (app.scene) app.scene.load(app.demoAge ?? 1).then(() => {
  app.demo(); app.ui.menu(); let last = performance.now(); const loop = n => { requestAnimationFrame(loop); const dt = (n - last) / 1000; last = n; app.scene.update(dt); app.ui.frame(); }; requestAnimationFrame(loop); loadFile('age0').catch(() => {});
}, e => { console.warn(e); app.ui.waiting('load.fail'); });
addEventListener('pointerdown', () => Snd.unlock(), { passive: true }); addEventListener('pagehide', () => { app.ses?.leave(); }); addEventListener('pageshow', e => { if (e.persisted) location.reload(); });
