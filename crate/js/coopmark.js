// Koop: Stelle markieren (Leon 04.12.2026, „Ping-Marker“). Taste X (Controller: LB + ↓) zeigt allen Mitspielern für ein paar Sekunden
// einen Pfeil in der Farbe des Markierenden mit Namen und dem, was dort ist („Kestrel K7“, „Kiste #12“, „Regal 2 · Ebene 1 · Fach 3“).
// Sichtbar durch Wände; liegt die Stelle außerhalb des Bildes, zeigt ein Pfeil am Bildrand hin (mit Entfernung).
// Netz: {t:'mk', i, p, l} – Gast → Host → alle anderen (coop.js leitet weiter und meldet app.events('coopMark', m)).
// Nur im Koop; je Spieler eine Markierung (neue ersetzt die alte). Schnittstelle (Tests): app.coopMark.list (Map id → Markierung), mark(ia), show(m)
import * as THREE from 'three';
import { LOOK_COL } from './coop.js';

const LIFE = 9, FADE = 1.5, RANGE = 60;
const RAY = ((0xffff) << 16) | (1 | 2 | 8 | 16);   // G.STATIC | ITEM | CASE | TRUCK (physics.js)
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const CSS = `
.mk-edge { position: fixed; z-index: 6; display: flex; align-items: center; gap: 6px; padding: 4px 9px 4px 5px; pointer-events: none; transform: translate(-50%, -50%);
  background: rgba(16,18,20,.82); border-left: 3px solid var(--c); font: 700 13px var(--cond, sans-serif); letter-spacing: .03em; color: #f1ead6; white-space: nowrap; }
.mk-edge i { display: inline-block; width: 0; height: 0; border-left: 7px solid transparent; border-right: 7px solid transparent; border-bottom: 12px solid var(--c); }
.mk-edge small { color: #a9a596; font-weight: 600; }`;

export class CoopMark {
  constructor() { this.name = 'coopmark'; this.list = new Map(); }
  init(app) {
    this.app = app; app.coopMark = this;
    const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    app.hooks.push({ owner: 'mark', key: (code, ia) => code === 'KeyX' && this.mark(ia) });
    app.on((n, d) => {
      if (n === 'coopMark') this.show(d);
      else if (n === 'newGame' || n === 'loaded' || (n === 'coop' && d?.left)) this.clear();
    });
  }
  // eigene Markierung setzen (Blick, bis 60 m) und verschicken
  mark(ia) {
    const a = this.app, C = a.coop;
    if (!C?.active) { a.ui?.toast(a.t('mk.solo'), 'info'); return true; }
    if (a.ui?.mode !== 'play' || a.player.ride) return false;
    if (performance.now() - (this.lastAt || 0) < 600) return true; this.lastAt = performance.now();
    const cam = a.camera, o = cam.getWorldPosition(new THREE.Vector3()), d = cam.getWorldDirection(new THREE.Vector3());
    const hit = a.phys.ray(o, d, RANGE, RAY), p = hit ? o.clone().addScaledVector(d, hit.toi) : o.clone().addScaledVector(d, 12);
    const m = { t: 'mk', i: C.guest ? C.myId : 0, p: p.toArray().map(v => Math.round(v * 1000) / 1000), l: hit ? this.label(ia, hit) : '' };
    if (C.host) C._toAll(m); else C._send(0, m);
    this.show(m); return true;
  }
  // was dort ist: Titel des Hinweises, als stünde man davor (Ware, Kiste, Regalfach, Station …)
  label(ia, hit) {
    const keep = { target: ia.target, far: ia.far };
    try { ia.target = hit; ia.far = hit; return String(ia.prompt?.()?.title || '').slice(0, 40); }
    catch (e) { return ''; }
    finally { ia.target = keep.target; ia.far = keep.far; }
  }
  who(id) {
    const C = this.app.coop, me = C?.guest ? C.myId : 0;
    if (id === me) return { name: this.app.t('coop.you'), col: LOOK_COL[this.app.settings.coopLook] || '#e7b21e', me: true };
    const P = C?.players.get(id); return { name: P?.name || '?', col: LOOK_COL[P?.look] || '#e7b21e' };
  }
  show(m) {
    const a = this.app; if (!m || !Array.isArray(m.p)) return;
    this.drop(m.i);
    const W = this.who(m.i), p = new THREE.Vector3(+m.p[0] || 0, +m.p[1] || 0, +m.p[2] || 0);
    const g = new THREE.Group(); g.position.copy(p); g.renderOrder = 10;
    // Schild mit Pfeil (Spitze auf der Stelle), feste Bildschirmgröße, durch Wände sichtbar
    const cv = document.createElement('canvas'); cv.width = 512; cv.height = 200; drawTag(cv, W, String(m.l || ''));
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    const spr = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, toneMapped: false, sizeAttenuation: false }));
    spr.center.set(.5, 0); spr.scale.set(.5, .195, 1); spr.renderOrder = 10; g.add(spr);
    // Ring auf der Stelle
    const ring = new THREE.Mesh(new THREE.RingGeometry(.16, .22, 32).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: W.col, transparent: true, opacity: .9, depthTest: false, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
    ring.position.y = .02; ring.renderOrder = 10; g.add(ring);
    a.scene.add(g);
    const edge = document.createElement('div'); edge.className = 'mk-edge'; edge.style.setProperty('--c', W.col); edge.hidden = true;
    edge.innerHTML = `<i></i><span>${esc(W.name)}</span><small></small>`; (document.getElementById('hud') || document.body).appendChild(edge);
    this.list.set(m.i, { id: m.i, g, spr, ring, edge, t: 0, t0: performance.now(), p, l: m.l || '' });
    a.audio?.play('mark');
    if (!W.me) a.ui?.toast(a.t('mk.toast', { name: W.name, what: m.l || a.t('mk.here') }), 'info');
  }
  drop(id) {
    const M = this.list.get(id); if (!M) return;
    M.g.parent?.remove(M.g); M.spr.material.map.dispose(); M.spr.material.dispose(); M.ring.geometry.dispose(); M.ring.material.dispose(); M.edge.remove();
    this.list.delete(id);
  }
  clear() { for (const id of [...this.list.keys()]) this.drop(id); }
  frame(dt) {
    if (!this.list.size) return;
    const a = this.app, cam = a.camera, play = a.ui?.mode === 'play', me = a.player.pos;
    for (const M of [...this.list.values()]) {
      M.t = (performance.now() - M.t0) / 1000; if (M.t > LIFE) { this.drop(M.id); continue; }   // echte Sekunden: Spielzeit läuft bei wenig fps (Schritt gedeckelt) und in Menüs langsamer → Pfeil blieb viel länger stehen
      const k = Math.min(1, (LIFE - M.t) / FADE), pulse = 1 + Math.sin(M.t * 7) * .08 * Math.max(0, 1 - M.t / 2);
      M.spr.material.opacity = k; M.ring.material.opacity = .9 * k; M.ring.scale.setScalar(pulse + M.t * .05);
      // außerhalb des Bildes: Hinweis am Rand
      const v = M.p.clone().project(cam), behind = v.z > 1, off = behind || Math.abs(v.x) > .96 || Math.abs(v.y) > .92;
      if (!play || !off) { if (!M.edge.hidden) M.edge.hidden = true; continue; }
      let x = behind ? -v.x : v.x, y = behind ? -v.y : v.y; const s = Math.max(Math.abs(x) / .9, Math.abs(y) / .84, 1e-3); x /= s; y /= s;
      M.edge.style.left = ((x + 1) / 2 * innerWidth) + 'px'; M.edge.style.top = ((1 - y) / 2 * innerHeight) + 'px';
      M.edge.querySelector('i').style.transform = `rotate(${Math.atan2(x, y)}rad)`;
      M.edge.querySelector('small').textContent = Math.round(Math.hypot(M.p.x - me.x, M.p.z - me.z)) + ' m';
      M.edge.style.opacity = k; M.edge.hidden = false;
    }
  }
}

function drawTag(cv, W, label) {
  const g = cv.getContext('2d'), w = cv.width; g.clearRect(0, 0, w, cv.height);
  g.font = '700 44px "Barlow Condensed", "Arial Narrow", sans-serif'; const nw = g.measureText(W.name).width;
  g.font = '600 34px "Barlow Condensed", "Arial Narrow", sans-serif'; const lw = label ? g.measureText(label).width : 0;
  const bw = Math.min(w - 8, Math.max(nw, lw) + 56), bx = (w - bw) / 2, bh = label ? 104 : 64;
  g.fillStyle = 'rgba(16,18,20,.86)'; g.beginPath(); g.roundRect(bx, 4, bw, bh, 12); g.fill();
  g.fillStyle = W.col; g.fillRect(bx, 4, 8, bh);
  g.fillStyle = '#f1ead6'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '700 44px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillText(W.name, w / 2 + 4, 38, bw - 30);
  if (label) { g.font = '600 34px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillStyle = '#c9c4b6'; g.fillText(label, w / 2 + 4, 84, bw - 30); }
  // Pfeil nach unten (Spitze = unterer Rand = Stelle)
  g.fillStyle = W.col; g.strokeStyle = 'rgba(0,0,0,.6)'; g.lineWidth = 5; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(w / 2, cv.height - 2); g.lineTo(w / 2 - 30, bh + 22); g.lineTo(w / 2 + 30, bh + 22); g.closePath(); g.stroke(); g.fill();
}
