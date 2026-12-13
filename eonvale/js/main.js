// Verdrahtung: Startbild, Sitzung (allein/Host/Gast), Szene und Oberfläche
import * as X from './sim.js';
import { Scene } from './scene.js';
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
  state(S) { const first = !this.S || this.S.code !== S.code; this.S = S; this.scene?.sync(S, this.me.id); if (first || !$('menu').hidden) { if (first && this.scene) this.scene.zoom = 1; this.ui.start(); if (S.time < 2 && S.run === 1) this.ui.banner(t('age.0'), t('age.in.0')); } else this.ui.update(); },
  act(a, b) { const r = this.ses?.act(a); if (r && !r.ok) this.ui.nope(b); this.ui.update(); return r; },
  hit(node) { if (!this.S || this.S.over || this.S.vote) return; Snd.unlock(); const r = this.ses.act({ t: 'hit', node }); if (!r.ok && r.why !== 'fast') this.ui.nope(this.ui.pins.get(node)?.e); },
  quit(msg) { this.ses?.leave(); this.ses = null; this.S = null; this.lastSt = ''; this.ui.rep = null; $('modal').hidden = true; this.ui.modalK = ''; document.documentElement.dataset.age = 0; this.demo(); this.ui.menu(msg); },
  // Hintergrund im Startbild: ein belebtes Tal in einem der drei Zeitalter
  demo() { if (!this.scene) return; const a = this.demoAge ?? 1, S = X.create('DEMQQ'); S.age = a; S.pop = [12, 34, 46][a]; S.bld = { home: [6, 9, 14][a], food: [3, 5, 8][a], wood: 3, stone: 3, know: [0, 2, 4][a], mill: a > 1 ? 3 : 0, bakery: a > 1 ? 2 : 0, mine: a > 1 ? 2 : 0, smith: a > 1 ? 2 : 0 }; S.paths = ['trade', 'lore'].slice(0, a); S.mon = { stage: X.MON[a].stages.length - 1, paid: true, work: 9999, done: true }; S.fire = 90; X.assignFree(S); this.scene.age = -1; this.scene.sync(S, ''); this.scene.tx = innerWidth > 820 ? -9 : 0; this.scene.tz = innerWidth > 820 ? .6 : 6; this.scene.zoom = innerWidth > 820 ? 1.2 : 1; this.scene._camera(); },
};
app.ui = new UI(app); app.ui.waiting('menu.loading');
try { app.scene = new Scene($('c'), n => app.hit(n)); app.scene.work = S => X.monStage(S).work; } catch (e) { console.warn(e); app.ui.waiting('gpu'); }
if (app.scene) {
  const go = app.ui.start.bind(app.ui); app.ui.start = () => { const s = app.scene; s.age = -1; s.warp = 0; s.t = 0; s.resize(); s.zoom = 1; s.tx = -1.2; s.tz = innerWidth > 820 ? .8 : -.6; s._camera(); s.sync(app.S, app.me.id); go(); };
  app.demo(); app.ui.menu(); let last = performance.now(); const loop = n => { requestAnimationFrame(loop); const dt = (n - last) / 1000; last = n; app.scene.update(dt); app.ui.frame(); }; requestAnimationFrame(loop);
}
addEventListener('pointerdown', () => Snd.unlock(), { passive: true }); addEventListener('pagehide', () => { app.ses?.leave(); }); addEventListener('pageshow', e => { if (e.persisted) location.reload(); });
window.__ev = app;
