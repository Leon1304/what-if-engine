// Firmenname & Logo (Gestalten, Stufe 2; Leon 03.12.2026). Benutzt von custom.js.
//   drawBadge(canvas, brand, layout) – Logo + Name als Canvas: 'wide' (Leuchtkasten), 'tall' (Firmenschild), 'decal' (Lkw-Tür, durchsichtig)
//   new Signs(app) – Leuchtkasten an der Südwand von Halle 1 (statt der Leuchtreklame; ist sie gekauft, in Neon-Optik), Kasten am Ostgiebel
//   über dem alten Neon-Schriftzug, Firmenschild auf einem Mast im Hof, Aufkleber auf beiden
//   Lkw-Türen (alle Lkw, auch nach Tausch). update(brand) zeichnet neu, wenn sich etwas ändert; sichtbar nur mit brand.on (gekauft).
// Alles prozedural (Rundkanten-Quader, Fasen, Halter, Kabelrohr, Fundamente); die Schildflächen leuchten (Emission = Zeichnung).
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { BRAND } from './data.js';

export const DEFAULT_NAME = 'CRATE & CALIBER';
const FONTS = { stencil: n => `${n}px 'Black Ops One', 'Barlow Condensed', sans-serif`, block: n => `700 ${n}px 'Barlow Condensed', 'Barlow', sans-serif` };
const LAYOUT = { wide: [1024, 256], strip: [2048, 234], tall: [1024, 560], decal: [512, 224] };
export const nameOf = B => (String(B?.name || '').trim() || DEFAULT_NAME).toUpperCase();

// ---------- Zeichen ----------
export function drawSym(g, sym, cx, cy, r, col) {
  g.save(); g.translate(cx, cy); g.fillStyle = g.strokeStyle = col; g.lineJoin = 'round'; g.lineCap = 'round';
  const P = pts => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x * r, y * r) : g.moveTo(x * r, y * r)); g.closePath(); };
  switch (sym) {
    case 'crosshair':
      g.lineWidth = r * .13; g.beginPath(); g.arc(0, 0, r * .72, 0, Math.PI * 2); g.stroke();
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { g.beginPath(); g.moveTo(dx * r * .32, dy * r * .32); g.lineTo(dx * r * 1.02, dy * r * 1.02); g.stroke(); }
      g.beginPath(); g.arc(0, 0, r * .1, 0, Math.PI * 2); g.fill(); break;
    case 'bullet':
      g.beginPath(); g.moveTo(-r * .3, -r * .1); g.quadraticCurveTo(-r * .3, -r * .78, 0, -r * 1.02); g.quadraticCurveTo(r * .3, -r * .78, r * .3, -r * .1); g.closePath(); g.fill();
      g.fillRect(-r * .34, -r * .02, r * .68, r * .86); g.fillRect(-r * .4, r * .84, r * .8, r * .16);
      g.globalCompositeOperation = 'destination-out'; g.fillRect(-r * .34, -r * .1, r * .68, r * .06); g.fillRect(-r * .34, r * .74, r * .68, r * .05); break;
    case 'shield':
      g.beginPath(); g.moveTo(0, -r); g.quadraticCurveTo(r * .55, -r * .72, r * .86, -r * .78); g.quadraticCurveTo(r * .9, r * .2, 0, r);
      g.quadraticCurveTo(-r * .9, r * .2, -r * .86, -r * .78); g.quadraticCurveTo(-r * .55, -r * .72, 0, -r); g.fill();
      g.globalCompositeOperation = 'destination-out'; g.lineWidth = r * .09;
      g.beginPath(); g.moveTo(0, -r * .7); g.quadraticCurveTo(r * .42, -r * .5, r * .64, -r * .55); g.quadraticCurveTo(r * .66, r * .1, 0, r * .72); g.quadraticCurveTo(-r * .66, r * .1, -r * .64, -r * .55); g.quadraticCurveTo(-r * .42, -r * .5, 0, -r * .7); g.stroke(); break;
    case 'crown':
      P([[-.95, .55], [-.95, -.45], [-.5, .05], [0, -.8], [.5, .05], [.95, -.45], [.95, .55]]); g.fill(); g.fillRect(-r * .95, r * .66, r * 1.9, r * .22);
      for (const x of [-.95, 0, .95]) { g.beginPath(); g.arc(x * r, (x ? -.55 : -.92) * r, r * .13, 0, Math.PI * 2); g.fill(); } break;
    case 'bolt': P([[.18, -1], [-.62, .12], [-.06, .12], [-.26, 1], [.62, -.18], [.06, -.18], [.3, -1]]); g.fill(); break;
    case 'star': { const pts = []; for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? .42 : 1; pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); } P(pts); g.fill(); break; }
    case 'diamond':
      P([[0, -1], [.82, -.18], [0, 1], [-.82, -.18]]); g.fill();
      g.globalCompositeOperation = 'destination-out'; g.lineWidth = r * .07;
      g.beginPath(); g.moveTo(-.82 * r, -.18 * r); g.lineTo(.82 * r, -.18 * r); g.moveTo(-.34 * r, -.18 * r); g.lineTo(0, r * .95); g.lineTo(.34 * r, -.18 * r); g.moveTo(-.34 * r, -.18 * r); g.lineTo(0, -r * .95); g.lineTo(.34 * r, -.18 * r); g.stroke(); break;
    case 'gear': {
      g.beginPath(); const n = 9;
      for (let i = 0; i < n * 4; i++) { const a = i / (n * 4) * Math.PI * 2, rr = (i % 4 === 1 || i % 4 === 2) ? 1 : .76; g.lineTo(Math.cos(a) * rr * r, Math.sin(a) * rr * r); }
      g.closePath(); g.moveTo(r * .34, 0); g.arc(0, 0, r * .34, 0, Math.PI * 2, true); g.fill('evenodd'); break;
    }
    default: break;
  }
  g.restore();
}
// rundes Rechteck
const rr = (g, x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
// Schrift so groß wie möglich in die Breite
function fitText(g, text, font, max, size) { let n = size; for (; n > 18; n -= 4) { g.font = FONTS[font](n); if (g.measureText(text).width <= max) break; } return n; }

export function drawBadge(cv, B, layout = 'wide', neon = false) {
  const [W, H] = LAYOUT[layout]; if (cv.width !== W) { cv.width = W; cv.height = H; }
  const g = cv.getContext('2d'), name = nameOf(B), font = BRAND.fonts.includes(B?.font) ? B.font : 'stencil', sym = BRAND.syms.includes(B?.sym) ? B.sym : 'none';
  const c1 = B?.c1 || '#f2efe6', c2 = B?.c2 || '#e7b21e', bg = B?.bg || '#1d1e20';
  g.clearRect(0, 0, W, H); g.textBaseline = 'middle';
  if (layout === 'decal') {   // durchsichtig, dunkle Kontur für Lesbarkeit auf jedem Lack
    const hasS = sym !== 'none', sx = H * .42, tx = hasS ? H * .86 : 14;
    if (hasS) { g.save(); g.shadowColor = 'rgba(0,0,0,.75)'; g.shadowBlur = 10; drawSym(g, sym, sx, H / 2, H * .34, c2); g.restore(); }
    const n = fitText(g, name, font, W - tx - 14, H * .42); g.lineWidth = Math.max(4, n * .1); g.strokeStyle = 'rgba(10,10,10,.8)'; g.strokeText(name, tx, H / 2 + 2);
    g.fillStyle = c1; g.fillText(name, tx, H / 2 + 2); return cv;
  }
  if (neon) {   // Leuchtreklame: dunkle Tafel, Röhrenschrift mit Glühen (Schrift c1, Zeichen c2)
    g.fillStyle = '#0c0e11'; g.fillRect(0, 0, W, H);
    const hasS = sym !== 'none', tx = hasS ? H * 1.02 : H * .3, n = fitText(g, name, font, W - tx - H * .3, H * .5);
    const glow = (col, fn) => { g.save(); g.shadowColor = col; for (const [b, a] of [[H * .22, .9], [H * .08, 1]]) { g.shadowBlur = b; g.globalAlpha = a; fn(col); } g.restore(); g.save(); g.globalAlpha = .75; fn('#ffffff', true); g.restore(); };
    if (hasS) glow(c2, (c, core) => { if (core) { g.globalCompositeOperation = 'lighter'; g.globalAlpha = .35; } drawSym(g, sym, H * .55, H / 2, H * .3, c); });
    glow(c1, (c, core) => { g.font = FONTS[font](core ? n * .985 : n); g.fillStyle = c; if (core) g.globalAlpha = .4; g.fillText(name, tx, H / 2 + 2); });
    return cv;
  }
  // Fläche mit leichtem Verlauf, Innenrahmen, Akzentstreifen
  rr(g, 0, 0, W, H, H * .06); g.fillStyle = bg; g.fill();
  const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, 'rgba(255,255,255,.10)'); gr.addColorStop(.5, 'rgba(255,255,255,0)'); gr.addColorStop(1, 'rgba(0,0,0,.25)'); g.fillStyle = gr; g.fill();
  const ins = Math.round(H * .06); rr(g, ins, ins, W - 2 * ins, H - 2 * ins, H * .04); g.lineWidth = Math.max(4, H * .022); g.strokeStyle = c2; g.globalAlpha = .85; g.stroke(); g.globalAlpha = 1;
  const hasS = sym !== 'none';
  if (layout === 'tall') {
    if (hasS) drawSym(g, sym, W / 2, H * .37, H * .21, c2);
    const n = fitText(g, name, font, W * .86, H * .2); g.textAlign = 'center'; g.fillStyle = c1;
    g.fillText(name, W / 2, hasS ? H * .75 : H / 2); g.fillStyle = c2; g.fillRect(W * .3, (hasS ? H * .75 : H / 2) + n * .58, W * .4, Math.max(4, H * .012)); g.textAlign = 'left';
  } else {
    const sx = H * .56, tx = hasS ? H * 1.06 : ins * 3;
    if (hasS) drawSym(g, sym, sx, H / 2, H * .3, c2);
    const n = fitText(g, name, font, W - tx - ins * 3, H * .5); g.fillStyle = c1; g.fillText(name, tx, H / 2 + 2);
    g.fillStyle = c2; g.fillRect(tx, H / 2 + n * .56, Math.min(W - tx - ins * 3, g.measureText(name).width), Math.max(4, H * .02));
  }
  return cv;
}

// ---------- 3D ----------
const metal = (c, r = .45, m = .6) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m });
const rbox = (w, h, d, rad = .02) => new RoundedBoxGeometry(w, h, d, 3, Math.min(rad, w / 2.2, h / 2.2, d / 2.2));
function faceMat(tex) { return new THREE.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: '#ffffff', emissiveIntensity: .8, roughness: .32, metalness: 0 }); }
function canvasTex(cv, app) { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = Math.min(8, app.renderer?.capabilities?.getMaxAnisotropy?.() || 4); return t; }

export class Signs {
  constructor(app) {
    this.app = app; this.sig = ''; this.on = false; this.cols = [];
    this.cv = { wide: document.createElement('canvas'), strip: document.createElement('canvas'), tall: document.createElement('canvas'), decal: document.createElement('canvas') };
    for (const k in this.cv) drawBadge(this.cv[k], null, k);
    this.tex = Object.fromEntries(Object.entries(this.cv).map(([k, c]) => [k, canvasTex(c, app)]));
    this.mFrame = metal('#24272b', .42, .55); this.mSteel = metal('#5d646b', .5, .7); this.mConc = metal('#9c9890', .9, 0); this.mAcc = metal('#e7b21e', .5, .3);
    this.root = new THREE.Group(); this.root.name = 'brand_signs'; this.root.visible = false; app.scene.add(this.root);
    this._wall(); this._facade(); this._pylon();
    this.decalMat = new THREE.MeshStandardMaterial({ map: this.tex.decal, transparent: true, roughness: .55, metalness: .1, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false });
    this.decalMat.userData.noBatch = true;
    document.fonts?.ready?.then(() => { this.sig = ''; });   // Schrift geladen → neu zeichnen
  }
  // Leuchtkasten an der Südwand von Halle 1 (Platz der Leuchtreklame): Rahmen, Lippe, leuchtende Fläche, Klemmen oben, Kabelrohr mit Dose
  _box(S, tex, name) {
    const g = new THREE.Group(); g.name = name;
    g.add(new THREE.Mesh(rbox(S.w + .12, S.h + .12, .16, .035), this.mFrame));
    const lip = new THREE.Mesh(rbox(S.w + .03, S.h + .03, .03, .012), this.mSteel); lip.position.z = .072; g.add(lip);
    const face = new THREE.Mesh(new THREE.PlaneGeometry(S.w, S.h), faceMat(tex)); face.position.z = .09; g.add(face);
    for (const x of [-S.w * .38, S.w * .38]) {   // Klemmen oben mit Schrauben
      const c = new THREE.Mesh(rbox(.14, .05, .2, .01), this.mSteel); c.position.set(x, S.h / 2 + .085, -.01); g.add(c);
      for (const dx of [-.04, .04]) { const b = new THREE.Mesh(new THREE.CylinderGeometry(.011, .011, .012, 8), this.mFrame); b.position.set(x + dx, S.h / 2 + .115, .03); g.add(b); }
    }
    return g;
  }
  _wall() {
    const S = BRAND.wall, g = this.wallG = this._box(S, this.tex.wide, 'brand_wall');
    g.position.fromArray(S.p); g.rotation.y = Math.PI;   // Fläche zeigt in die Halle (−z)
    const cx = S.w / 2 - .2, pipe = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, 1.1, 10), this.mSteel); pipe.position.set(cx, -S.h / 2 - .6, -.05); g.add(pipe);
    for (const y of [-.35, -.85]) { const cl = new THREE.Mesh(rbox(.06, .03, .05, .008), this.mSteel); cl.position.set(cx, -S.h / 2 + y, -.05); g.add(cl); }
    const box = new THREE.Mesh(rbox(.14, .14, .08, .015), this.mFrame); box.position.set(cx, -S.h / 2 - 1.2, -.04); g.add(box);
    this.root.add(g);
  }
  // Kasten am Ostgiebel über dem Tor (deckt den alten Neon-Schriftzug ab)
  _facade() {
    const S = BRAND.facade, g = this.facG = this._box(S, this.tex.strip, 'brand_facade');
    g.position.fromArray(S.p); g.rotation.y = Math.PI / 2;   // Fläche zeigt nach +x (Hof/Straße)
    this.root.add(g);
  }
  // Firmenschild im Hof: Mast auf Betonfundament mit Fußplatte, Knotenblech, Leuchtkasten mit zwei Flächen (Straße/Hof), Akzentleiste, Abdeckung
  _pylon() {
    const S = BRAND.pylon, g = this.pylG = new THREE.Group(); g.name = 'brand_pylon'; g.position.fromArray(S.p);
    const cy = S.top + S.h / 2, postH = cy;
    const f = new THREE.Mesh(rbox(.6, .24, .6, .04), this.mConc); f.position.y = .12; g.add(f);
    const fl = new THREE.Mesh(rbox(.34, .03, .34, .008), this.mSteel); fl.position.y = .255; g.add(fl);
    for (const [dx, dz] of [[-.12, -.12], [.12, -.12], [-.12, .12], [.12, .12]]) { const n = new THREE.Mesh(new THREE.CylinderGeometry(.018, .018, .045, 6), this.mSteel); n.position.set(dx, .29, dz); g.add(n); }
    const p = new THREE.Mesh(new THREE.CylinderGeometry(.09, .1, postH, 16), this.mFrame); p.position.y = postH / 2 + .24; g.add(p);
    const ring = new THREE.Mesh(new THREE.CylinderGeometry(.105, .105, .5, 16), this.mAcc); ring.position.y = .75; g.add(ring);   // Anfahrschutz in Akzentfarbe
    const gus = new THREE.Mesh(rbox(.04, .3, .5, .01), this.mSteel); gus.position.y = S.top - .1; g.add(gus);
    const cab = new THREE.Mesh(rbox(.3, S.h + .14, S.w + .14, .04), this.mFrame); cab.position.y = cy; g.add(cab);
    for (const s of [1, -1]) {
      const lip = new THREE.Mesh(rbox(.02, S.h + .04, S.w + .04, .008), this.mSteel); lip.position.set(s * .15, cy, 0); g.add(lip);
      const face = new THREE.Mesh(new THREE.PlaneGeometry(S.w, S.h), faceMat(this.tex.tall)); face.position.set(s * .164, cy, 0); face.rotation.y = s * Math.PI / 2; g.add(face);
    }
    const acc = new THREE.Mesh(rbox(.32, .07, S.w + .16, .02), this.mAcc); acc.position.y = cy - S.h / 2 - .11; g.add(acc);
    const cap = new THREE.Mesh(rbox(.36, .06, S.w + .2, .02), this.mSteel); cap.position.y = cy + S.h / 2 + .1; g.add(cap);
    this.root.add(g); g.updateMatrixWorld(true);
    this.pylBoxes = [{ c: [0, postH / 2 + .24, 0], h: [.1, postH / 2, .1], q: [0, 0, 0, 1] }, { c: [0, .12, 0], h: [.3, .12, .3], q: [0, 0, 0, 1] },
      { c: [0, cy, 0], h: [.15, S.h / 2 + .07, S.w / 2 + .07], q: [0, 0, 0, 1] }];
  }
  // Aufkleber an beiden Fahrerhaus-Türen eines Lkw (Fläche aus den Kabinenteilen ermittelt; nach Lkw-Tausch neu)
  _truck(T) {
    const o = T?.obj; if (!o || o.userData.brandDecal) return;
    o.updateMatrixWorld(true); const inv = o.matrixWorld.clone().invert(), cab = new THREE.Box3(), gl = new THREE.Box3(), all = new THREE.Box3();
    o.traverse(c => { if (!c.isMesh || c.userData.brandDecal) return; const b = new THREE.Box3().setFromObject(c).applyMatrix4(inv), n = c.material?.name || ''; all.union(b); if (/truck_tan|truck_cab|veh_cab/.test(n)) cab.union(b); if (n === 'glass') gl.union(b); });
    if (cab.isEmpty()) return;
    const x0 = gl.isEmpty() ? cab.min.x + .3 : gl.min.x, x1 = gl.isEmpty() ? cab.min.x + 1.3 : gl.max.x, yTop = gl.isEmpty() ? cab.max.y - .8 : gl.min.y - .06;
    const w = Math.min(1.0, (x1 - x0) * .82), h = w * LAYOUT.decal[1] / LAYOUT.decal[0], cx = (x0 + x1) / 2 + (x1 - x0) * .11, cy = yTop - h / 2 - .06;   // etwas zur Türmitte (Griff vorn)
    const grp = new THREE.Group(); grp.userData.brandDecal = true; grp.name = 'brand_decal';
    for (const s of [1, -1]) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), this.decalMat); m.userData.brandDecal = true; m.position.set(cx, cy, s * (cab.max.z + .006)); m.rotation.y = s > 0 ? 0 : Math.PI; m.renderOrder = 2; grp.add(m); }
    o.add(grp); o.userData.brandDecal = grp; grp.visible = this.on;
  }
  update(B) {
    const on = !!B?.on, sig = JSON.stringify(B || {});
    for (const T of this.app.stations?.trucks || []) { this._truck(T); const d = T.obj?.userData.brandDecal; if (d) d.visible = on; }
    // Leuchtreklame (Ausbau „neon“): mit Schildern ausgeblendet, das Wandschild übernimmt in Neon-Optik
    const N = this.app.stations?.neon, neon = !!N?.obj; if (N?.obj) N.obj.visible = !on;
    const NL = this.app.stations?.neonLight; if (NL) { NL.userData.col0 ||= NL.color.clone(); if (on) NL.color.set(B.c1 || '#f2efe6'); else NL.color.copy(NL.userData.col0); }
    if (sig === this.sig && on === this.on && neon === this.neon) return;
    this.sig = sig; this.neon = neon;
    for (const k in this.cv) { drawBadge(this.cv[k], B, k, k === 'wide' && neon); this.tex[k].needsUpdate = true; }
    this.mAcc.color.set(B?.c2 || '#e7b21e');
    if (on !== this.on) {
      this.on = on; this.root.visible = on;
      this.app.phys.removeColliders(this.cols); this.cols = [];
      if (on) this.cols = this.app.phys.addStatic(this.pylBoxes, this.pylG, { type: 'wall' });
    }
  }
}
