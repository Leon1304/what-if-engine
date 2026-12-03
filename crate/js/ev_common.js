// Gemeinsame Helfer der Hallen-Ereignisse (ev_hall.js, ev_staff.js, ev_truck.js, ev_weather.js, radio.js, achievements.js).
// Zustand: alles Gespeicherte liegt in eco.S.hx (wird mit dem Spielstand gespeichert und im Koop vom Host an die Gäste gegeben).
//   hx(app) → eco.S.hx (legt fehlende Teile an) · h01(...) deterministischer Zufall 0..1 · sub(app, text) Untertitel
//   pickSoft(ia, list) → nächstes weiches Ziel (Kugel) unter dem Fadenkreuz · placeProp(...) Modell an Spot/Ersatzplatz
//   Track (Laufweg als reine Funktion der Zeit): makeTrack(app, pts) · trackAt(track, τ, speed) → { x, z, h, dist, moving, i, done }
import * as THREE from 'three';

export const UP = new THREE.Vector3(0, 1, 0);
export const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, k) => a + (b - a) * k;
export const sstep = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const wrapA = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };

// ---------- Zustand ----------
export function hx(app) {
  const S = app.eco?.S; if (!S) return null;
  const H = S.hx || (S.hx = {});
  H.v ||= 1; H.dirty ||= {}; H.wet ||= {}; H.pen ||= {}; H.mood ||= {}; H.ach ||= {}; H.st ||= {}; H.log ||= [];
  return H;
}
// Zähler für Erfolge/Statistik (hx.st)
export const stat = (app, k, n = 1) => { const H = hx(app); if (!H) return 0; H.st[k] = (H.st[k] || 0) + n; return H.st[k]; };
// kleines Vorfall-Protokoll (Pinnwand): neueste zuerst, höchstens 12
export function note(app, key, v = {}) { const H = hx(app); if (!H) return; H.log.unshift({ t: Math.round(app.eco.S.time), k: key, v }); if (H.log.length > 12) H.log.length = 12; }

// ---------- deterministischer Zufall (Seed + Zahlen) ----------
export function h01(...xs) {
  let h = 0x9e3779b9 | 0;
  for (const x of xs) { h = Math.imul(h ^ (Math.floor(x * 1000) | 0), 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16; }
  return (h >>> 0) / 4294967296;
}
export const seedOf = app => app.eco?.S.seed || 1;
export const pickOf = (arr, r) => arr[Math.min(arr.length - 1, Math.floor(r * arr.length))];

// ---------- Untertitel (Ansager, Prüfer, Radio) ----------
let subEl = null, subT = 0, subPri = 0;
export function sub(app, text, { who = '', dur = 4.5, pri = 1, col = '#ffd34d' } = {}) {
  if (!text) return;
  if (subEl && subT > 0 && pri < subPri) return;
  if (!subEl) {
    subEl = document.createElement('div'); subEl.id = 'ev-sub';
    subEl.style.cssText = 'position:fixed;left:50%;bottom:17%;transform:translateX(-50%);max-width:62vw;padding:8px 16px;border-radius:10px;background:rgba(14,15,17,.72);color:#f2efe6;'
      + 'font:600 20px/1.3 "Barlow Condensed","Arial Narrow",sans-serif;text-align:center;pointer-events:none;z-index:40;transition:opacity .35s;opacity:0;text-shadow:0 1px 2px #000';
    document.body.appendChild(subEl);
  }
  subEl.innerHTML = (who ? `<b style="color:${col}">${esc(who)}:</b> ` : '') + esc(text);
  subEl.style.opacity = '1'; subT = dur; subPri = pri; app._evSub = { text, who, t: app.time };
}
export function subTick(dt) { if (subT > 0 && (subT -= dt) <= 0 && subEl) subEl.style.opacity = '0'; }
export const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// ---------- weiche Ziele (Tiere, Pfützen, Schneehaufen …): Kugel um p mit Radius r ----------
const _o = new THREE.Vector3(), _d = new THREE.Vector3();
export function pickSoft(ia, list, reach = 3.2) {
  if (!ia?.origin || !ia?.dir) return null;
  const far = ia.far ? ia.far.toi + .35 : 1e9;
  let best = null;
  for (const T of list) {
    if (!T || !T.p) continue;
    _o.copy(T.p).sub(ia.origin); const tc = _o.dot(ia.dir); if (tc < 0) continue;
    const d2 = _o.lengthSq() - tc * tc, r = T.r || .3; if (d2 > r * r) continue;
    const toi = tc - Math.sqrt(Math.max(0, r * r - d2));
    if (toi > (T.reach || reach) || toi > far) continue;
    if (!best || toi < best.toi) best = { ...T, toi };
  }
  return best;
}
// Abstand Strahl ↔ Punkt (für „in die Richtung klatschen“)
export function rayDist(ia, p) { _d.copy(p).sub(ia.origin); const tc = Math.max(0, _d.dot(ia.dir)); return { d: Math.sqrt(Math.max(0, _d.lengthSq() - tc * tc)), t: tc }; }

// ---------- Modelle aufstellen: Spot aus der Halle, sonst Ersatzplatz [x, y, z, gier] (siehe ASSETS.md „Spots für Ereignis-Modelle“) ----------
export function placeProp(app, type, name, spot, fb) {
  const W = app.world; if (!W) return null;
  if (!W.spots[spot] && fb) W.spots[spot] = { p: new THREE.Vector3(fb[0], fb[1], fb[2]), q: new THREE.Quaternion().setFromAxisAngle(UP, fb[3] || 0), ud: { fallback: 1 } };
  const have = W.stations.find(s => s.spot === spot); if (have) return have;
  const st = W.place(type, name, spot); if (!st) return null;
  st.obj.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  app._evNavDirty = true;   // Laufwege neu (staff.nav), einmal je Bild gesammelt
  return st;
}
export function navRebuild(app) { if (!app._evNavDirty) return; app._evNavDirty = false; try { app.staff?.nav?.build(); app.staff?._breakSpots?.(); } catch (e) { console.warn('[ev] nav', e); } }

// ---------- Laufweg als reine Funktion der Zeit ----------
// pts: [[x, z, wait?, look?], …] Wegpunkte; zwischen ihnen A* (staff.nav), an jedem Punkt optional warten (s).
export function makeTrack(app, pts) {
  const nav = app.staff?.nav, out = [];
  for (let i = 0; i < pts.length; i++) {
    const [x, z, wait = 0] = pts[i];
    if (i === 0) { out.push([+x.toFixed(2), +z.toFixed(2), wait]); continue; }
    const a = new THREE.Vector3(out[out.length - 1][0], 0, out[out.length - 1][1]), b = new THREE.Vector3(x, 0, z);
    let path = null; try { path = nav?.path(a, b); } catch (e) { path = null; }
    const mid = (path && path.length ? path : [b]).slice(0, -1);
    for (const p of mid) if (Math.hypot(p.x - out[out.length - 1][0], p.z - out[out.length - 1][1]) > .05) out.push([+p.x.toFixed(2), +p.z.toFixed(2), 0]);
    out.push([+x.toFixed(2), +z.toFixed(2), wait]);
  }
  return out;
}
export function trackLen(track) { let L = 0; for (let i = 1; i < track.length; i++) L += Math.hypot(track[i][0] - track[i - 1][0], track[i][1] - track[i - 1][1]); return L; }
export function trackDur(track, speed) { let T = track[0]?.[2] || 0; for (let i = 1; i < track.length; i++) T += Math.hypot(track[i][0] - track[i - 1][0], track[i][1] - track[i - 1][1]) / speed + (track[i][2] || 0); return T; }
export function trackAt(track, tau, speed) {
  const r = { x: 0, z: 0, h: 0, dist: 0, moving: false, i: 0, done: false, waitT: 0 };
  if (!track?.length) return r;
  let t = Math.max(0, tau), dist = 0, h = 0;
  r.x = track[0][0]; r.z = track[0][1];
  if (t < (track[0][2] || 0)) { r.waitT = t; return r; }
  t -= track[0][2] || 0;
  for (let i = 1; i < track.length; i++) {
    const [x0, z0] = track[i - 1], [x1, z1, w = 0] = track[i], L = Math.hypot(x1 - x0, z1 - z0), T = L / speed;
    if (L > 1e-4) h = Math.atan2(x1 - x0, z1 - z0);
    if (t < T) { const k = T > 0 ? t / T : 1; r.x = x0 + (x1 - x0) * k; r.z = z0 + (z1 - z0) * k; r.dist = dist + L * k; r.h = h; r.moving = true; r.i = i; return r; }
    t -= T; dist += L;
    if (t < w) { r.x = x1; r.z = z1; r.dist = dist; r.h = h; r.i = i; r.waitT = t; return r; }
    t -= w;
  }
  const L = track[track.length - 1]; r.x = L[0]; r.z = L[1]; r.dist = dist; r.h = h; r.i = track.length - 1; r.done = true; return r;
}

// ---------- kleine Leinwand-Sprites (Zzz, Ausrufezeichen) ----------
const _spr = new Map();
export function textSprite(txt, { col = '#ffffff', bg = null, font = '700 96px "Barlow Condensed","Arial Narrow",sans-serif', w = 256, h = 128 } = {}) {
  const key = [txt, col, bg, font, w, h].join('|');
  let M = _spr.get(key);
  if (!M) {
    const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const g = cv.getContext('2d');
    if (bg) { g.fillStyle = bg; g.beginPath(); g.roundRect(4, 4, w - 8, h - 8, 24); g.fill(); }
    g.fillStyle = col; g.font = font; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 8; g.strokeStyle = 'rgba(0,0,0,.55)';
    g.strokeText(txt, w / 2, h / 2); g.fillText(txt, w / 2, h / 2);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    M = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, toneMapped: false }); _spr.set(key, M);
  }
  const s = new THREE.Sprite(M.clone()); s.scale.set(w / h * .3, .3, 1); s.renderOrder = 4; return s;
}

// ---------- Erst-Hinweise (anderes Modul baut app.firstTime; Texte first.<id> liegen in i18n_hall.js) ----------
export const FIRST_IDS = ['ev.pigeons', 'ev.cat', 'ev.power', 'ev.leak', 'ev.wrongDelivery', 'ev.inspector', 'ev.truckStuck', 'ev.storm', 'radio', 'achievements'];
export function first(app, id) { try { app.firstTime?.(id); } catch (e) { /* Modul fehlt */ } }

// Spieler gerade „im Spiel“ (nicht Menü/Tutorial)? Ereignisse melden sich nur dann laut
export const live = app => !!(app.started && app.eco && app.ui?.mode !== 'menu');
// Abstand Kamera ↔ Punkt
export const camDist = (app, p) => app.camera.position.distanceTo(p);
// Positionsklang über life.snd (Lautstärke nach Abstand, Stereo nach Richtung)
export function snd(app, name, p, vol = 1, range = 30) { if (app.life?.snd) app.life.snd(name, p, vol, range); else app.audio?.play(name, { vol }); }
