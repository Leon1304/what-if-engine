// Oberflächen: Abnutzung & Details, feines Korn, glänzender Hallenboden.
//  1. Decals (app.gfx('decals')): Ölflecken, Lkw-Reifenspuren (Tor → Ladebucht), Hubwagen-/Staplerspuren entlang der Laufwege (nav_*),
//     Risse, Schmutzfächer + Schuhabdrücke an den Toren, Wasserränder, Schmutz an der Wandkante, Kaugummi draußen, Kippen (Instanzen).
//     Alles flach auf dem Boden (Höhe aus den Bodenflächen der Halle), nie in Wänden (Rapier-Abfrage), ein Atlas (Canvas, nur Deckung),
//     eine Mesh mit Multiplizier-Mischung (dunkelt den beleuchteten Boden ab → passt zu Licht, Schatten, Lightmap, Nässe) + eine Instanz-Mesh Kippen.
//  2. Korn (app.gfx('grain')): Welt-Raum-Rauschen auf Farbe + Rauheit je Palettenmaterial (Beton, Asphalt, Backstein, Wellblech, Holz, Stahl),
//     Wände mit Schmutzkante unten und Laufspuren (Wasser/Rost), Bodenmarkierungen mit Abrieb. Per onBeforeCompile, vorhandene Patches bleiben.
//  3. Bodenspiegelung (app.gfx('floorRefl')): je Halle (Halle 1, Halle 2, Labor) eine box-projizierte Umgebungs-Cubemap (PMREM),
//     selten neu aufgenommen (eine Würfelseite je Bild), nur auf Innenböden, Rauheit mit polierten/stumpfen Flecken.
// Modul (app.use): init · refresh · applySettings · frame(dt). Schnittstelle: surface.capture() (Spiegelung neu aufnehmen), surface.decals (Mesh)
import * as THREE from 'three';
import * as A from './assets.js';
import { G } from './physics.js';

// ---------- Materialgruppen (Palettennamen aus blender/core.py PAL und den Bauskripten) ----------
// [Art, Stärke]: 1 Boden · 2 Mauer/Putz · 3 Wellblech · 4 Holz · 5 Stahl · 6 Markierung
const KIND = {};
const put = (k, amp, names) => { for (const n of names) KIND[n] = [k, amp]; };
put(1, 1, ['concrete', 'concrete_d', 'auto_concrete', 'labr_floor', 'labr_floor_d', 'hall_ground']);
put(1, 1.6, ['asphalt', 'hall_asph_p']);
put(1, .5, ['shop_tile_a', 'shop_tile_b']);
put(2, 1, ['brick', 'brick_d', 'hall_brick_l', 'hall_brick_l2', 'hall_brick_b', 'hall_brick_g', 'labr_brick_l', 'mortar', 'hall_socle', 'labr_socle', 'hall_coping', 'labr_coping']);
put(2, .7, ['hall_plaster', 'shop_plaster', 'shop_paint', 'shop_paint_d', 'shop_dado', 'hall_panel']);
put(3, 1, ['tin_red', 'hall_tin_b', 'hall_tin_c', 'hall_tin_g', 'hall_tin_k', 'labr_tin', 'lab_tin', 'roof']);
put(4, 1, ['wood', 'wood_d', 'hall_wood_old', 'labr_batten', 'labr_ply', 'prop_wood2', 'decor_crate', 'decor_crate_d']);
put(5, 1, ['steel_blue', 'steel_grey', 'hall_frame', 'hall_post', 'hall_plate', 'hall_fence', 'hall_cab', 'lab_steel', 'lab_steel_d', 'frame_dark']);
put(6, 1, ['paint_w', 'hazard_y', 'hazard_k']);
// Bodenmaterialien mit Spiegelung (nur innen, nur waagerechte Flächen)
const REFL = new Set(['concrete', 'concrete_d', 'auto_concrete', 'labr_floor', 'labr_floor_d', 'hall_plate', 'paint_w', 'hazard_y', 'hazard_k']);
// Böden, auf denen Decals liegen dürfen
const FLOOR = new Set(['concrete', 'concrete_d', 'auto_concrete', 'labr_floor', 'labr_floor_d', 'asphalt', 'hall_asph_p', 'hall_ground', 'paint_w', 'hazard_y', 'hazard_k', 'hall_crack']);

// Räume für die Spiegelung (Welt, three.js-Achsen): Box etwas größer als der Innenraum, Oberkante ≈ Lampenhöhe (dort stimmt die Projektion)
const ROOMS = [
  { id: 'hall1', min: [-16.3, -.05, -11.3], max: [16.3, 5.95, 11.3], c: [0, 2.6, 0] },
  { id: 'hall2', min: [-36.5, -.05, -11.3], max: [-15.9, 5.7, 11.3], c: [-26.2, 2.6, 0] },
  { id: 'lab', min: [-48.3, -.05, -4.3], max: [-36.6, 2.75, 4.3], c: [-42.5, 1.5, 0] },
];
const CUBE = 128;   // Würfelseite (PMREM: 384 × 512)

// ---------- Zufall (fest, gleiche Welt bei jedem Start) ----------
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ---------- Rauschtextur (kachelbar): R große Flecken · G mittel · B feines Korn · A mittel/fein ----------
function noiseTexture(N = 256) {
  const layer = (period, seed) => {
    const r = rng(seed), g = new Float32Array(period * period); for (let i = 0; i < g.length; i++) g[i] = r();
    const out = new Float32Array(N * N);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const fx = x / N * period, fy = y / N * period, x0 = Math.floor(fx), y0 = Math.floor(fy);
      let tx = fx - x0, ty = fy - y0; tx = tx * tx * (3 - 2 * tx); ty = ty * ty * (3 - 2 * ty);
      const x1 = (x0 + 1) % period, y1 = (y0 + 1) % period;
      const a = g[y0 * period + x0], b = g[y0 * period + x1], c = g[y1 * period + x0], d = g[y1 * period + x1];
      out[y * N + x] = a + (b - a) * tx + (c - a) * ty + (a - b - c + d) * tx * ty;
    }
    return out;
  };
  const fbm = (oct, seed) => { const out = new Float32Array(N * N); let s = 0; for (const [p, w] of oct) { const l = layer(p, seed++); s += w; for (let i = 0; i < out.length; i++) out[i] += l[i] * w; }
    let lo = 1e9, hi = -1e9; for (const v of out) { lo = Math.min(lo, v); hi = Math.max(hi, v); } for (let i = 0; i < out.length; i++) out[i] = (out[i] - lo) / (hi - lo); return out; };
  const ch = [fbm([[4, .5], [8, .27], [16, .14], [32, .09]], 11), fbm([[16, .5], [32, .3], [64, .2]], 31), fbm([[128, .55], [256, .45]], 51), fbm([[32, .4], [64, .35], [128, .25]], 71)];
  const data = new Uint8Array(N * N * 4);
  for (let i = 0; i < N * N; i++) for (let c = 0; c < 4; c++) data[i * 4 + c] = Math.round(ch[c][i] * 255);
  const t = new THREE.DataTexture(data, N, N, THREE.RGBAFormat);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.userData.crisp = false;   // Boden-Atlas: kein Schrift-Bias (crisp.js), sonst flimmert die Ferne t.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY; t.needsUpdate = true;
  return t;
}

// ---------- Atlas (1024², nur Deckung im Rotkanal; Farbe je Decal als Vertexattribut) ----------
const AT = 1024;
const TILES = {
  oil0: [0, 0, 256, 256], oil1: [256, 0, 256, 256], oil2: [512, 0, 256, 256], oil3: [768, 0, 256, 256],
  crack0: [0, 256, 256, 256], crack1: [256, 256, 256, 256], crack2: [512, 256, 256, 256], crack3: [768, 256, 256, 256],
  tire: [0, 512, 512, 128], jack: [512, 512, 512, 128],
  smear: [0, 640, 256, 256], prints: [256, 640, 256, 256], ring: [512, 640, 256, 256], blotch: [768, 640, 256, 256],
  gum: [0, 896, 128, 128], gum2: [128, 896, 128, 128], hair: [256, 896, 256, 128], lane: [512, 896, 256, 128], spill: [768, 896, 256, 128],
};
function atlas() {
  const cv = document.createElement('canvas'); cv.width = cv.height = AT;
  const g = cv.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, AT, AT);
  const TAU = Math.PI * 2, r = rng(7);
  const clip = ([x, y, w, h], pad = 6) => { g.save(); g.beginPath(); g.rect(x + pad, y + pad, w - 2 * pad, h - 2 * pad); g.clip(); };
  const blob = (x, y, rad, a, hard = .35) => { const gr = g.createRadialGradient(x, y, 0, x, y, rad); gr.addColorStop(0, `rgba(255,255,255,${a})`); gr.addColorStop(hard, `rgba(255,255,255,${a * .9})`); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.beginPath(); g.arc(x, y, rad, 0, TAU); g.fill(); };
  // Ölflecken: unregelmäßiger Fleck, dunkler Rand, Spritzer
  for (let k = 0; k < 4; k++) {
    const T = TILES['oil' + k], [x, y, s] = T, cx = x + s / 2, cy = y + s / 2; clip(T);
    const n = 6 + (r() * 6 | 0);
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = r() * s * .16; blob(cx + Math.cos(a) * d, cy + Math.sin(a) * d, s * (.1 + r() * .14), .42, .78); }
    g.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 5; i++) { const a = r() * TAU, d = r() * s * .08; blob(cx + Math.cos(a) * d, cy + Math.sin(a) * d, s * (.05 + r() * .07), .14, .3); }
    g.globalCompositeOperation = 'source-over';
    for (let i = 0; i < 16; i++) { const a = r() * TAU, d = s * (.2 + r() * .24); blob(cx + Math.cos(a) * d, cy + Math.sin(a) * d, s * (.008 + r() * .026), .55 + r() * .3, .6); }
    if (k === 3) for (let i = 0; i < 9; i++) { const a = -.6 + r() * .3, d = s * (.18 + i * .03); blob(cx + Math.cos(a) * d, cy + Math.sin(a) * d * .5, s * (.012 + r() * .012), .7, .6); }   // Tropfspur
    g.restore();
  }
  // Risse: Zufallslauf mit Verzweigungen, weicher Hof + feine Linie
  const walk = (T, px, py, ang, len, w, depth, segs) => {
    const pts = [[px, py]]; let k = 0;
    while (k < len) { ang += (r() - .5) * .55; const st = 5 + r() * 7; px += Math.cos(ang) * st; py += Math.sin(ang) * st; k += st; pts.push([px, py]);
      if (depth < 2 && r() < .045) walk(T, px, py, ang + (r() < .5 ? 1 : -1) * (.5 + r() * .7), len * (.25 + r() * .25), w * .6, depth + 1, segs); }
    segs.push({ pts, w });
  };
  for (let k = 0; k < 4; k++) {
    const T = TILES['crack' + k], [x, y, s] = T; clip(T); const segs = [];
    walk(T, x + 14, y + s * (.3 + r() * .4), (r() - .5) * .5, s * 1.05, 1.5 + r() * .8, 0, segs);
    if (k % 2) walk(T, x + s * (.3 + r() * .4), y + 14, Math.PI / 2 + (r() - .5) * .4, s * .7, 1.6, 1, segs);
    g.lineCap = g.lineJoin = 'round';
    for (const pass of [[4, .06], [2.2, .2], [1, 1]]) for (const sg of segs) { g.strokeStyle = `rgba(255,255,255,${pass[1]})`; g.lineWidth = sg.w * pass[0] * (pass[0] > 1 ? .7 : 1); g.beginPath(); g.moveTo(...sg.pts[0]); for (const p of sg.pts) g.lineTo(...p); g.stroke(); }
    g.restore();
  }
  // nahtlos wiederholbare Bahn: zeichnet f(dx) bei dx, dx−W und dx+W
  const wrap = (T, f) => { clip(T, 0); g.save(); g.beginPath(); g.rect(T[0], T[1] + 3, T[2], T[3] - 6); g.clip(); for (const o of [-T[2], 0, T[2]]) f(o); g.restore(); g.restore(); };
  // Reifenspur (Lkw): Profilblöcke in zwei Reihen, Gummiabrieb dazwischen
  wrap(TILES.tire, o => {
    const [x, y, w, h] = TILES.tire, gr = g.createLinearGradient(0, y + 8, 0, y + h - 8);
    gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.18, 'rgba(255,255,255,.28)'); gr.addColorStop(.82, 'rgba(255,255,255,.28)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    if (o === 0) { g.fillStyle = gr; g.fillRect(x, y + 8, w, h - 16); }
    for (let i = 0; i < w; i += 22) {
      for (const [y0, y1, sh] of [[y + 18, y + 60, 7], [y + 68, y + 110, -7]]) {
        const xx = x + o + i + (y0 > y + 60 ? 11 : 0); g.fillStyle = `rgba(255,255,255,${.45 + .25 * Math.sin(i * .37 + y0)})`;
        g.beginPath(); g.moveTo(xx, y0); g.lineTo(xx + 11, y0); g.lineTo(xx + 11 + sh, y1); g.lineTo(xx + sh, y1); g.closePath(); g.fill();
      }
    }
  });
  // Hubwagen-/Staplerspur: weiches Band mit Längsstreifen
  { const r2 = rng(99), streaks = Array.from({ length: 80 }, () => [r2() * 512, 38 + r2() * 52, 20 + r2() * 220, .5 + r2() * 2.5, .15 + r2() * .4]);
    wrap(TILES.jack, o => {
      const [x, y, w, h] = TILES.jack;
      if (o === 0) { const gr = g.createLinearGradient(0, y + 30, 0, y + h - 30); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.5, 'rgba(255,255,255,.72)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(x, y + 30, w, h - 60); }
      for (const [sx, sy, sl, sw, sa] of streaks) { g.fillStyle = `rgba(255,255,255,${sa})`; g.fillRect(x + o + sx, y + sy, sl, sw); }
    }); }
  // Fahrgasse: breites, weiches Schmutzband mit Längsschlieren (nahtlos)
  { const r3 = rng(123), sm = Array.from({ length: 60 }, () => [r3() * 256, 14 + r3() * 100, 30 + r3() * 160, 1 + r3() * 5, .05 + r3() * .16]);
    wrap(TILES.lane, o => {
      const [x, y, w, h] = TILES.lane;
      if (o === 0) { const gr = g.createLinearGradient(0, y + 6, 0, y + h - 6); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(.3, 'rgba(255,255,255,.3)'); gr.addColorStop(.5, 'rgba(255,255,255,.38)'); gr.addColorStop(.7, 'rgba(255,255,255,.3)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(x, y + 6, w, h - 12); }
      for (const [sx, sy, sl, sw, sa] of sm) { g.fillStyle = `rgba(255,255,255,${sa * Math.sin(Math.PI * (sy - 6) / (h - 12))})`; g.fillRect(x + o + sx, y + sy, sl, sw); }
    }); }
  // Schmutzfächer (Torseite unten dicht, nach oben ausdünnend)
  { const T = TILES.smear, [x, y, s] = T; clip(T);
    for (let i = 0; i < 1400; i++) { const v = Math.pow(r(), 1.8), px = x + 8 + r() * (s - 16), py = y + s - 8 - v * (s - 16); g.fillStyle = `rgba(255,255,255,${(.12 + r() * .5) * (1 - v * .8)})`; const q = .6 + r() * 2.4; g.fillRect(px, py, q, q * (.6 + r())); }
    for (let i = 0; i < 9; i++) blob(x + s * (.15 + r() * .7), y + s * (.7 + r() * .25), s * (.12 + r() * .14), .16, .2);
    g.restore(); }
  // Schuhabdrücke (verstreut, verschiedene Richtungen)
  { const T = TILES.prints, [x, y, s] = T; clip(T);
    const shoe = (px, py, ang, a) => { g.save(); g.translate(px, py); g.rotate(ang); g.fillStyle = `rgba(255,255,255,${a})`;
      g.beginPath(); g.ellipse(9, 0, 13, 9, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(-16, 0, 7.5, 7, 0, 0, TAU); g.fill();
      g.globalCompositeOperation = 'destination-out'; g.fillStyle = 'rgba(0,0,0,.55)'; for (let k = -2; k <= 18; k += 4) g.fillRect(k, -9, 1.6, 18); for (let k = -22; k <= -10; k += 4) g.fillRect(k, -7, 1.4, 14);
      g.restore(); };
    let px = x + 40, py = y + s - 40, ang = -Math.PI / 2 + (r() - .5) * .5;
    for (let i = 0; i < 7; i++) { const side = i % 2 ? 1 : -1; shoe(px + Math.cos(ang + Math.PI / 2) * 9 * side, py + Math.sin(ang + Math.PI / 2) * 9 * side, ang, .22 + r() * .3); px += Math.cos(ang) * 36; py += Math.sin(ang) * 36; ang += (r() - .5) * .5; }
    for (let i = 0; i < 6; i++) shoe(x + 40 + r() * (s - 80), y + 40 + r() * (s - 80), r() * TAU, .12 + r() * .2);
    g.restore(); }
  // Wasserrand (eingetrockneter Fleck): unregelmäßiger Ring + schwache Füllung
  { const T = TILES.ring, [x, y, s] = T, cx = x + s / 2, cy = y + s / 2; clip(T);
    const pts = []; for (let i = 0; i <= 64; i++) { const a = i / 64 * TAU; pts.push([cx + Math.cos(a) * s * (.33 + .07 * Math.sin(a * 3 + 1) + .03 * Math.sin(a * 7)), cy + Math.sin(a) * s * (.3 + .06 * Math.cos(a * 2))]); }
    g.fillStyle = 'rgba(255,255,255,.12)'; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();
    for (const [lw, a] of [[7, .14], [2.2, .5]]) { g.strokeStyle = `rgba(255,255,255,${a})`; g.lineWidth = lw; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); }
    g.restore(); }
  // Schmutzwolke (Wandkante, Ecken)
  { const T = TILES.blotch, [x, y, s] = T; clip(T);
    for (let i = 0; i < 14; i++) blob(x + s * (.2 + r() * .6), y + s * (.25 + r() * .5), s * (.1 + r() * .2), .2, .1);
    for (let i = 0; i < 500; i++) { const a = r() * TAU, d = Math.sqrt(r()) * s * .4; g.fillStyle = `rgba(255,255,255,${.1 + r() * .35})`; const q = .8 + r() * 2; g.fillRect(x + s / 2 + Math.cos(a) * d, y + s / 2 + Math.sin(a) * d, q, q); }
    g.restore(); }
  // Kaugummi: flache Scheiben
  for (const k of ['gum', 'gum2']) { const T = TILES[k], [x, y, s] = T; clip(T);
    for (let i = 0; i < (k === 'gum' ? 7 : 4); i++) { const px = x + 16 + r() * (s - 32), py = y + 16 + r() * (s - 32), rad = 2.5 + r() * 3.5; g.fillStyle = 'rgba(255,255,255,.85)'; g.beginPath(); g.ellipse(px, py, rad, rad * (.75 + r() * .25), r() * 3, 0, TAU); g.fill(); blob(px, py, rad * 1.8, .25, .4); }
    g.restore(); }
  // Haarrisse (lang, fein) und Verschüttetes (Labor)
  { const T = TILES.hair, segs = []; clip(T); walk(T, T[0] + 10, T[1] + 64, (r() - .5) * .2, 260, 1.4, 1, segs);
    g.lineCap = g.lineJoin = 'round'; for (const pass of [[3, .15], [1, .8]]) for (const sg of segs) { g.strokeStyle = `rgba(255,255,255,${pass[1]})`; g.lineWidth = sg.w * pass[0]; g.beginPath(); g.moveTo(...sg.pts[0]); for (const p of sg.pts) g.lineTo(...p); g.stroke(); }
    g.restore(); }
  { const T = TILES.spill, [x, y, w, h] = T; clip(T);
    for (let i = 0; i < 7; i++) blob(x + w * (.25 + r() * .5), y + h * (.35 + r() * .3), h * (.15 + r() * .2), .3, .7);
    for (let i = 0; i < 20; i++) blob(x + w * (.1 + r() * .8), y + h * (.15 + r() * .7), h * (.02 + r() * .04), .5, .7);
    g.restore(); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.NoColorSpace; t.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true;
  return t;
}
const uvRect = name => { const [x, y, w, h] = TILES[name]; return [x / AT, 1 - (y + h) / AT, (x + w) / AT, 1 - y / AT]; };   // flipY: Canvas oben = v 1

// ---------- Shader-Teile ----------
const SF_COMMON = /* glsl */`
uniform sampler2D tSfN; uniform float uSfK, uSfPol;
varying vec3 vSfW; varying vec3 vSfN;
vec2 sfPlane(vec3 p, vec3 n) { vec3 a = abs(n); return a.y > max(a.x, a.z) ? p.xz : (a.x > a.z ? p.zy : p.xy); }
`;
function cubeUVChunk() {
  let s = THREE.ShaderChunk.cube_uv_reflection_fragment;
  s = s.replace('#ifdef ENVMAP_TYPE_CUBE_UV', ''); const e = s.lastIndexOf('#endif'); s = s.slice(0, e) + s.slice(e + 6);
  for (const [a, b] of [[/\bcubeUV_/g, 'sfCubeUV_'], [/\bCUBEUV_/g, 'SF_CUBEUV_'], [/\bgetFace\b/g, 'sfGetFace'], [/\bgetUV\b/g, 'sfGetUV'], [/\bbilinearCubeUV\b/g, 'sfBilinearCubeUV'], [/\broughnessToMip\b/g, 'sfRoughnessToMip'], [/\btextureCubeUV\b/g, 'sfTextureCubeUV']]) s = s.replace(a, b);
  const maxMip = Math.log2(CUBE);
  return `#define SF_CUBEUV_TEXEL_WIDTH ${(1 / (3 * Math.max(CUBE, 112))).toFixed(10)}\n#define SF_CUBEUV_TEXEL_HEIGHT ${(1 / (4 * CUBE)).toFixed(10)}\n#define SF_CUBEUV_MAX_MIP ${maxMip.toFixed(1)}\n` + s;
}
const SF_REFL = () => /* glsl */`
uniform sampler2D tSfR0, tSfR1, tSfR2; uniform vec3 uSfMin[3], uSfMax[3], uSfC[3]; uniform vec3 uSfRK;
${cubeUVChunk()}
float sfIn(vec3 p, vec3 mn, vec3 mx) { vec3 d = min(p - mn, mx - p); return step(0., d.y) * smoothstep(.0, .35, min(d.x, d.z)); }
vec3 sfBox(vec3 P, vec3 R, vec3 mn, vec3 mx, vec3 C) { vec3 tf = max((mx - P) / R, (mn - P) / R); return P + R * min(min(tf.x, tf.y), tf.z) - C; }
vec3 sfReflect(vec3 rad, vec3 nV, float rough) {
  vec3 N = inverseTransformDirection(nV, viewMatrix);
  if (N.y < .8 || vSfW.y > .2) return rad;
  vec3 w = vec3(sfIn(vSfW, uSfMin[0], uSfMax[0]), sfIn(vSfW, uSfMin[1], uSfMax[1]), sfIn(vSfW, uSfMin[2], uSfMax[2])) * uSfRK;
  float ws = w.x + w.y + w.z; if (ws < .002) return rad;
  vec3 V = normalize(cameraPosition - vSfW), R = reflect(-V, N); R.y = max(R.y, .003); R = normalize(R);
  vec3 c = vec3(0.);
  if (w.x > .001) c += w.x * sfTextureCubeUV(tSfR0, sfBox(vSfW, R, uSfMin[0], uSfMax[0], uSfC[0]), rough).rgb;
  if (w.y > .001) c += w.y * sfTextureCubeUV(tSfR1, sfBox(vSfW, R, uSfMin[1], uSfMax[1], uSfC[1]), rough).rgb;
  if (w.z > .001) c += w.z * sfTextureCubeUV(tSfR2, sfBox(vSfW, R, uSfMin[2], uSfMax[2], uSfC[2]), rough).rgb;
  return mix(rad, c / ws, clamp(ws, 0., 1.));
}
`;
// Farbe/Rauheit je Art (nach color_fragment; sfR wirkt nach roughnessmap_fragment). Art/Stärke/Politur als #define je Material
// (kleine Programme; ein Über-Shader mit allen Zweigen war auf Metal ~4× langsamer), an/aus über Uniforms (kein Neu-Übersetzen beim Umschalten).
const SF_GRAIN = /* glsl */`
float sfR = 0.;
if (uSfK + uSfPol > 0.) {
  vec3 sfn = normalize(vSfN); vec2 sfp = sfPlane(vSfW, sfn);
  vec4 sfA = texture2D(tSfN, sfp * .031 + .17), sfB = texture2D(tSfN, sfp * .47 + .53);
  float big = sfA.r - .5, mid = sfA.g - .5, med = sfB.g - .5, fine = sfB.b - .5, fine2 = sfB.a - .5;
  float K = uSfK * SF_AMP;
#ifdef SF_POLISH
  float polm = smoothstep(-.1, .16, big * .9 + mid * .9 + med * .35);   // polierte (glatt) / stumpfe Flecken
#endif
#if SF_KIND == 1
  diffuseColor.rgb *= 1. + K * (big * .26 + mid * .16 + med * .07 + fine * .1);
  sfR = uSfK * (mid * .14 + fine * .06);
#ifdef SF_POLISH
  sfR += uSfPol * (mix(-.24, .06, polm) + fine2 * .05);
#endif
#elif SF_KIND == 2 || SF_KIND == 3
  float wall = 1. - smoothstep(.3, .55, abs(sfn.y));
  diffuseColor.rgb *= 1. + K * (big * .16 + mid * .12 + fine * (SF_KIND == 3 ? .05 : .12) + fine2 * .05);
  sfR = uSfK * (mid * .12 + med * .06);
  float hz = abs(sfn.x) > abs(sfn.z) ? vSfW.z : vSfW.x;
  float st = texture2D(tSfN, vec2(hz * 1.15, vSfW.y * .045) + .31).g;
  float drip = smoothstep(.57, .8, st) * smoothstep(-.12, .2, big + mid * .5) * (1. - smoothstep(1.5, 4.5, vSfW.y) * .5);
  float bot = 1. - smoothstep(.0, .3 + .9 * sfA.g, vSfW.y);
  float gr = wall * uSfK * clamp(bot * .75 + drip * .55, 0., 1.);
#if SF_KIND == 3
  diffuseColor.rgb *= mix(vec3(1.), vec3(.74, .55, .42), gr); sfR += gr * .15;
#else
  diffuseColor.rgb *= mix(vec3(1.), vec3(.72, .68, .62), gr);
#endif
#elif SF_KIND == 4
  diffuseColor.rgb *= 1. + K * (mid * .16 + med * .14 + fine * .12);
  sfR = uSfK * med * .12;
#elif SF_KIND == 5
  diffuseColor.rgb *= 1. + K * (big * .1 + med * .08 + fine * .05);
  sfR = uSfK * (med * .2 + fine * .08);
#else
  diffuseColor.rgb *= 1. + uSfK * fine * .06;
  float fl = step(.8, sfn.y) * (1. - step(.1, vSfW.y));
  float wear = smoothstep(.06, .4, med * 1.3 + fine * 1.1 + big * .7 + fine2 * .6 + .02);
  vec3 base = vSfW.x > 16.25 ? vec3(.045, .047, .052) : vec3(.58, .56, .53) * (1. + big * .2);
  diffuseColor.rgb = mix(diffuseColor.rgb, base, fl * uSfK * wear * .72);
  sfR += fl * uSfK * wear * .15;
#ifdef SF_POLISH
  sfR -= uSfPol * fl * .12 * polm;
#endif
#endif
}
`;

const SF_REFL_SRC = SF_REFL();

export class Surface {
  constructor() { this.name = 'surface'; this.patched = new Set(); this.rooms = []; this.job = null; this.lastTod = -1; this.lastCap = -1e9; this.t = 0; this.frameN = 0; }
  init(app) {
    this.app = app;
    this.U = {
      tSfN: { value: noiseTexture() }, uSfK: { value: 1 }, uSfPol: { value: 1 },
      tSfR0: { value: null }, tSfR1: { value: null }, tSfR2: { value: null },
      uSfMin: { value: ROOMS.map(r => new THREE.Vector3(...r.min)) }, uSfMax: { value: ROOMS.map(r => new THREE.Vector3(...r.max)) }, uSfC: { value: ROOMS.map(r => new THREE.Vector3(...r.c)) },
      uSfRK: { value: new THREE.Vector3(0, 0, 0) },
    };
    this.state = {}; this._apply();
    this.patchAll();
    try { this._buildDecals(); } catch (e) { console.error('[surface] Decals', e); }
  }
  refresh() { this.patchAll(); this._roomsFromWorld(); this.dirty = true; }   // Ausbau/Laden: Spiegelung bei Gelegenheit neu (nicht bei jedem Kauf sofort)
  applySettings() {
    const a = this.app, st = this._apply();
    this.patchAll();
    const dec = a.gfx('decals'); if (this.decals) this.decals.visible = dec; if (this.butts) this.butts.visible = dec;
    if (this.decals) this.decals.material.uniforms.uGam.value = a.settings.quality === 'low' ? 1 / 2.2 : 1;
    // Spiegelung: aus → Würfel nicht mehr benutzen; an → nur neu aufnehmen, wenn noch keiner da ist (Stufenwechsel ändert das Licht kaum)
    if (!st.refl) { this.U.uSfRK.value.set(0, 0, 0); this.job = null; } else if (!this.rooms.some(r => r?.ok)) this.lastCap = -1e9; else this.U.uSfRK.value.set(...[0, 1, 2].map(i => this.rooms[i]?.ok && this._active(i) ? 1 : 0));
  }
  _apply() {
    const a = this.app, st = this.state = { grain: !!a.gfx('grain'), refl: !!a.gfx('floorRefl') };
    this.U.uSfK.value = st.grain ? 1 : 0; this.U.uSfPol.value = st.refl ? 1 : 0;
    return st;
  }
  // ---------- Korn + Spiegelung als Materialpatch ----------
  patchAll() {
    for (const m of A.allMaterials()) this._patch(m);
    this.app.scene.traverse(o => { if (o.isMesh && o.material) for (const m of [].concat(o.material)) this._patch(m); });
  }
  _patch(m) {
    if (this.patched.has(m) || !m.isMeshStandardMaterial || m.transparent) return;
    const k = KIND[m.name]; if (!k) return;
    this.patched.add(m);
    const U = this.U, refl = REFL.has(m.name), polish = refl && m.name !== 'hall_plate';
    const prev = m.onBeforeCompile && m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null;
    const defs = `#define SF_KIND ${k[0]}\nuniform float uSfAmp;\n#define SF_AMP uSfAmp\n${polish ? '#define SF_POLISH\n' : ''}`;   // Stärke als Uniform je Material: gleiche Art = ein Shader (vorher je Stärke ein eigener → viele Programmwechsel)
    const amp = { value: k[1] };
    m.onBeforeCompile = (sh, r) => {
      prev?.(sh, r);
      const fs = sh.fragmentShader, vs = sh.vertexShader;
      if (!fs.includes('#include <color_fragment>') || !fs.includes('#include <roughnessmap_fragment>') || !vs.includes('#include <worldpos_vertex>') || (refl && !fs.includes('#include <lights_fragment_end>'))) { console.warn('[surface] Shader-Anker fehlen:', m.name); return; }
      Object.assign(sh.uniforms, { tSfN: U.tSfN, uSfK: U.uSfK, uSfPol: U.uSfPol, uSfAmp: amp });
      if (refl) Object.assign(sh.uniforms, { tSfR0: U.tSfR0, tSfR1: U.tSfR1, tSfR2: U.tSfR2, uSfMin: U.uSfMin, uSfMax: U.uSfMax, uSfC: U.uSfC, uSfRK: U.uSfRK });
      sh.vertexShader = 'varying vec3 vSfW; varying vec3 vSfN;\n' + vs.replace('#include <worldpos_vertex>', `#include <worldpos_vertex>
        { vec4 sw = vec4(transformed, 1.); vec3 sn = objectNormal;
        #ifdef USE_INSTANCING
          sw = instanceMatrix * sw; sn = mat3(instanceMatrix) * sn;
        #endif
          vSfW = (modelMatrix * sw).xyz; vSfN = normalize(mat3(modelMatrix) * sn); }`);
      let f = fs.replace('#include <common>', '#include <common>\n' + defs + SF_COMMON + (refl ? SF_REFL_SRC : ''))
        .replace('#include <color_fragment>', '#include <color_fragment>\n' + SF_GRAIN)
        .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n  roughnessFactor = clamp(roughnessFactor + sfR, .04, 1.);');
      if (refl) f = f.replace('#include <lights_fragment_end>', '#if defined( RE_IndirectSpecular )\n  radiance = sfReflect(radiance, normal, material.roughness);\n#endif\n#include <lights_fragment_end>');
      sh.fragmentShader = f;
    };
    const pk = m.customProgramCacheKey.bind(m);
    m.customProgramCacheKey = () => pk() + `|sf${k[0]}${polish ? 'p' : ''}${refl ? 'r' : ''}`;
    m.needsUpdate = true;
  }

  // ---------- Bodenspiegelung: Würfelkameras je Raum ----------
  _roomsFromWorld() {
    const lab = this.app.lab?.inner;   // Labor-Innenraum (lab.glb), falls vorhanden
    if (lab && !lab.isEmpty()) { const r = ROOMS[2], mn = lab.min, mx = lab.max; r.min = [mn.x - .25, -.05, mn.z - .25]; r.max = [mx.x + .25, Math.min(mx.y, 2.75), mx.z + .25]; r.c = [(mn.x + mx.x) / 2, 1.4, (mn.z + mx.z) / 2];
      this.U.uSfMin.value[2].set(...r.min); this.U.uSfMax.value[2].set(...r.max); this.U.uSfC.value[2].set(...r.c); }
  }
  _room(i) {
    if (this.rooms[i]) return this.rooms[i];
    const R = this.app.renderer, def = ROOMS[i];
    const rt = new THREE.WebGLCubeRenderTarget(CUBE, { type: THREE.HalfFloatType, generateMipmaps: false });
    const cam = new THREE.CubeCamera(.08, 160, rt); cam.position.set(...def.c); cam.updateMatrixWorld(true);
    this.pmrem ||= new THREE.PMREMGenerator(R);
    return this.rooms[i] = { rt, cam, out: null, ok: false };
  }
  // Würfel neu aufnehmen (alle Räume, je Bild eine Seite)
  capture() { if (this.state.refl) this.job = { room: 0, face: 0 }; }
  _active(i) { const a = this.app; return i === 0 || (i === 1 ? !!a.zones?.hall2Open?.() : !!a.lab?.avail?.()); }
  _step() {
    const J = this.job, a = this.app, R = a.renderer;
    while (J.room < ROOMS.length && !this._active(J.room)) { this.U.uSfRK.value.setComponent(J.room, 0); J.room++; }
    if (J.room >= ROOMS.length) { this.job = null; return; }
    const P = this._room(J.room), cams = P.cam.children;
    P.cam.position.set(...ROOMS[J.room].c); P.cam.updateMatrixWorld(true);
    // Hände/Werkzeug an der Kamera nicht mitspiegeln – aber nur sie, nicht die Kamera samt Taschenlampe (SpotLight): sonst zählt three.js
    // hier ein Spotlicht weniger und braucht für jedes gespiegelte Material eine zweite Shader-Fassung (Ruckler beim ersten Spiegelbild)
    const prevT = R.getRenderTarget(), hid = [];
    for (const c of a.camera.children) if (!c.isLight && c.visible) { c.visible = false; hid.push(c); }
    try { R.setRenderTarget(P.rt, J.face); a.lightPool ? a.lightPool.wrap(() => R.render(a.scene, cams[J.face]), cams[J.face]) : R.render(a.scene, cams[J.face]); }
    finally { R.setRenderTarget(prevT); for (const c of hid) c.visible = true; }
    if (++J.face >= 6) {
      P.out = this.pmrem.fromCubemap(P.rt.texture, P.out);
      this.U['tSfR' + J.room].value = P.out.texture; this.U.uSfRK.value.setComponent(J.room, 1); P.ok = true;
      J.room++; J.face = 0;
    }
  }
  frame(dt) {
    this.t += dt; this.frameN++;
    if (!this.state.refl) return;
    if (this.job) { this._step(); return; }
    // neu aufnehmen: anfangs (nach ein paar Bildern, Lichter stehen), nach Einstellungen, Ausbau (Halle 2/Labor), Tageszeit
    const a = this.app, tod = a.light?.tod ?? .5, act = [0, 1, 2].map(i => this._active(i)).join();
    if (this.frameN < 8) return;
    if (this.lastCap < -1e8 || act !== this.lastAct || (this.dirty && this.t - this.lastCap > 8) || (Math.abs(tod - this.lastTod) > .05 && this.t - this.lastCap > 20) || Math.abs(tod - this.lastTod) > .2) {
      this.dirty = false;
      this.lastAct = act; this.lastTod = tod; this.lastCap = this.t; this.capture();
    }
  }

  // ---------- Decals ----------
  _floorGrid() {
    // waagerechte, niedrige Flächen (Boden, Platten, Matten …) der statischen Gebäude in ein 1-m-Raster
    const a = this.app, roots = [a.world.hall, a.world.annex?.obj, ...(a.world.optional || []).map(o => o.obj), a.zones?.h2?.grp, a.lab?.grp, a.shop?.grp].filter(Boolean);
    const cells = new Map(), key = (x, z) => x * 4096 + z, va = new THREE.Vector3(), vb = new THREE.Vector3(), vc = new THREE.Vector3(), n = new THREE.Vector3();
    for (const root of roots) {
      root.updateMatrixWorld(true);
      root.traverse(o => {
        if (!o.isMesh || o.isInstancedMesh || !o.geometry?.attributes.position) return;
        const mat = [].concat(o.material)[0], name = mat?.name || '', pos = o.geometry.attributes.position, idx = o.geometry.index, cnt = idx ? idx.count : pos.count;
        if (mat?.transparent && !FLOOR.has(name)) return;
        for (let i = 0; i < cnt; i += 3) {
          const i0 = idx ? idx.getX(i) : i, i1 = idx ? idx.getX(i + 1) : i + 1, i2 = idx ? idx.getX(i + 2) : i + 2;
          va.fromBufferAttribute(pos, i0).applyMatrix4(o.matrixWorld); if (va.y > .9) continue;
          vb.fromBufferAttribute(pos, i1).applyMatrix4(o.matrixWorld); vc.fromBufferAttribute(pos, i2).applyMatrix4(o.matrixWorld);
          if (vb.y > .9 || vc.y > .9) continue;
          n.subVectors(vc, vb).cross(va.clone().sub(vb)); const l = n.length(); if (l < 1e-9 || Math.abs(n.y) / l < .9) continue;
          const T = [va.x, va.y, va.z, vb.x, vb.y, vb.z, vc.x, vc.y, vc.z, name];
          const x0 = Math.floor(Math.min(va.x, vb.x, vc.x)), x1 = Math.floor(Math.max(va.x, vb.x, vc.x)), z0 = Math.floor(Math.min(va.z, vb.z, vc.z)), z1 = Math.floor(Math.max(va.z, vb.z, vc.z));
          if ((x1 - x0 + 1) * (z1 - z0 + 1) > 4000) continue;   // riesige Ebenen (Gelände außen) nicht
          for (let x = x0; x <= x1; x++) for (let z = z0; z <= z1; z++) { const kk = key(x, z); let c = cells.get(kk); if (!c) cells.set(kk, c = []); c.push(T); }
        }
      });
    }
    // Höhe + Material der obersten waagerechten Fläche (unter 0,9 m) an x, z
    return (x, z) => {
      const c = cells.get(key(Math.floor(x), Math.floor(z))); let best = null;
      if (c) for (const T of c) {
        const d = (T[5] - T[8]) * (T[0] - T[6]) + (T[6] - T[3]) * (T[2] - T[8]); if (Math.abs(d) < 1e-12) continue;
        const l1 = ((T[5] - T[8]) * (x - T[6]) + (T[6] - T[3]) * (z - T[8])) / d, l2 = ((T[8] - T[2]) * (x - T[6]) + (T[0] - T[6]) * (z - T[8])) / d, l3 = 1 - l1 - l2;
        if (l1 < -1e-4 || l2 < -1e-4 || l3 < -1e-4) continue;
        const y = l1 * T[1] + l2 * T[4] + l3 * T[7]; if (!best || y > best.y) best = { y, mat: T[9] };
      }
      return best || { y: 0, mat: x > 16.3 ? 'asphalt' : '' };   // Hof: Asphaltfläche ist ein großes Gelände-Dreieck
    };
  }
  // Rechteck (Mitte, Halbmaße, Drehung) schneidet feste Kollision zwischen 3 cm und 1,2 m? (Wände, Schwellen, Pfeiler, Zäune)
  _blocked(x, z, hx, hz, ang) {
    const ph = this.app.phys, R = ph.R; if (!R) return false; let hit = false;
    const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), ang);
    ph.world.intersectionsWithShape({ x, y: .62, z }, { x: q.x, y: q.y, z: q.z, w: q.w }, new R.Cuboid(Math.max(.02, hx), .58, Math.max(.02, hz)), () => { hit = true; return false; }, undefined, ((0xffff) << 16) | G.STATIC);
    return hit;
  }
  _buildDecals() {
    const a = this.app, S = a.world.spots, r = rng(2024), floor = this._floorGrid();
    { const pw = a.phys.world, ts = pw.timestep; pw.timestep = 1e-6; pw.step(); pw.timestep = ts; }   // Broad-Phase kennt die Wände
    const P = [], UV = [], C = [], I = []; let nv = 0, placed = 0, rejected = 0; const byTile = {}, why = {};
    // Quad flach auf dem Boden; prüft 5 Bodenpunkte (gleiche Höhe, Bodenmaterial) und Wände
    const quad = (x, z, w, l, ang, tile, tint, op, opt = {}) => {
      const ca = Math.cos(ang), sa = Math.sin(ang), hw = w / 2, hl = l / 2;
      const pts = [[-hl, -hw], [hl, -hw], [hl, hw], [-hl, hw]].map(([u, v]) => [x + u * ca - v * sa, z + u * sa + v * ca]);
      const h0 = floor(x, z); if (!FLOOR.has(h0.mat)) { rejected++; why[tile + ':mat:' + h0.mat] = (why[tile + ':mat:' + h0.mat] || 0) + 1; return false; }
      for (const [px, pz] of opt.loose ? [] : pts) { const h = floor(px, pz); if (Math.abs(h.y - h0.y) > .012 || !FLOOR.has(h.mat)) { rejected++; why[tile + ':edge:' + h.mat] = (why[tile + ':edge:' + h.mat] || 0) + 1; return false; } }
      if (!opt.noWall && this._blocked(x, z, hl * .92, hw * .92, -ang)) { rejected++; why[tile + ':wall'] = (why[tile + ':wall'] || 0) + 1; return false; }
      const y = h0.y + .006, [u0, v0, u1, v1] = uvRect(tile), op4 = [].concat(op);
      pts.forEach(([px, pz], i) => { P.push(px, y, pz); UV.push(i === 0 || i === 3 ? u0 : u1, i < 2 ? v0 : v1); C.push(tint[0], tint[1], tint[2], op4[i] ?? op4[0]); });
      I.push(nv, nv + 2, nv + 1, nv, nv + 3, nv + 2); nv += 4; placed++; byTile[tile] = (byTile[tile] || 0) + 1; return true;
    };
    // Band entlang einer Polylinie (Spur): Segmente je Kachellänge, Deckkraft weich ein-/ausblenden, versperrte Stücke fallen weg
    const ribbon = (pts, w, tile, tileLen, tint, op, seed = 1) => {
      const rr = rng(seed), L = []; let tot = 0;
      for (let i = 1; i < pts.length; i++) { const d = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(d); tot += d; }
      if (tot < .3) return;
      const at = s => { let i = 0; while (i < L.length - 1 && s > L[i]) { s -= L[i]; i++; } const k = Math.min(1, s / Math.max(1e-6, L[i])); return [pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k]; };
      const n = Math.max(1, Math.round(tot / tileLen)), seg = tot / n, ph = rr() * 6;
      const fade = s => Math.min(1, s / 1.2, (tot - s) / 1.2) * (.55 + .45 * (.5 + .5 * Math.sin(s * .7 + ph)) * (.6 + .4 * Math.sin(s * 2.3 + ph * 2)));
      for (let i = 0; i < n; i++) {
        const s0 = i * seg, s1 = s0 + seg, p0 = at(s0), p1 = at(s1), dx = p1[0] - p0[0], dz = p1[1] - p0[1];
        quad((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, w, Math.hypot(dx, dz) + .01, Math.atan2(dz, dx), tile, tint, [fade(s0) * op, fade(s1) * op, fade(s1) * op, fade(s0) * op]);
      }
    };
    const bez = (p0, p1, p2, n = 24) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, u = 1 - t; return [u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]]; });
    const offset = (pts, d) => pts.map((p, i) => { const q = pts[Math.min(pts.length - 1, i + 1)], o = pts[Math.max(0, i - 1)], dx = q[0] - o[0], dz = q[1] - o[1], l = Math.hypot(dx, dz) || 1; return [p[0] - dz / l * d, p[1] + dx / l * d]; });
    const OIL = [.16, .15, .14], DIRT = [.6, .56, .5], RUB = [.36, .36, .37], CRK = [.32, .31, .3];
    const pick = a => a[(r() * a.length) | 0];
    const inBox = (x0, z0, x1, z1) => [x0 + r() * (x1 - x0), z0 + r() * (z1 - z0)];

    // --- Lkw-Reifenspuren im Hof: Einfahrt (spot_gate) → Ladebucht, je Bucht zwei Rad-Linien, zwei Durchgänge
    const gate = S.spot_gate?.p || new THREE.Vector3(41.6, 0, -3.75);
    for (const b of ['spot_bay_1', 'spot_bay_2', 'spot_bay_3']) {
      const bp = S[b]?.p; if (!bp) continue;
      for (let pass = 0; pass < 2; pass++) {
        const j = (r() - .5) * .5, c = bez([bp.x - 3.2, bp.z + j], [gate.x - 9 + r() * 3, bp.z + j * 2], [gate.x + 1.5, gate.z + (r() - .5) * 1.2], 30);
        for (const side of [-.98, .98]) ribbon(offset(c, side), .34, 'tire', 1.25, [.42, .42, .43], pass ? .5 : .75, (b.length * 7 + pass * 3 + (side > 0 ? 1 : 0)) | 0);
      }
      // Ölflecken unter dem Motor (Fahrerhaus zeigt nach +x) und an der Rampe
      for (let k = 0; k < 2; k++) quad(bp.x + 2.4 + r() * 1.4, bp.z + (r() - .5) * .9, .5 + r() * .5, .5 + r() * .7, r() * 6.28, 'oil' + (r() * 4 | 0), OIL, .5 + r() * .25);
      quad(bp.x - 3.4 + r(), bp.z + (r() - .5) * 1.5, .3 + r() * .3, .3 + r() * .4, r() * 6.28, 'oil3', OIL, .55);
    }
    // --- Hubwagen-/Staplerspuren entlang der Laufwege in den Hallen (nav_*-Kanten, je 2–3 Bahnen)
    const nav = Object.entries(S).filter(([n]) => n.startsWith('nav_')), byName = new Map(nav);
    const parse = l => { if (!l) return []; if (Array.isArray(l)) return l; try { const j = JSON.parse(l); return Array.isArray(j) ? j : []; } catch (e) { return String(l).split(/[ ,;]+/).filter(Boolean); } };
    const done = new Set(); let ei = 0;
    for (const [n, s] of nav) for (const m of parse(s.ud?.links)) {
      const t = byName.get(m), k = n < m ? n + '|' + m : m + '|' + n; if (!t || done.has(k)) continue; done.add(k);
      const p0 = s.p, p1 = t.p, inside = p => p.x > -48 && p.x < 16.2 && Math.abs(p.z) < 11.2; if (!inside(p0) || !inside(p1)) continue;
      const len = Math.hypot(p1.x - p0.x, p1.z - p0.z); if (len < .8) continue;
      // Fahrgasse: breites Schmutzband + Radspuren links/rechts (Stapler/Hubwagen), leicht geschwungen
      const dx = (p1.x - p0.x) / len, dz = (p1.z - p0.z) / len, bend = (r() - .5) * .5;
      const c = bez([p0.x, p0.z], [(p0.x + p1.x) / 2 - dz * bend, (p0.z + p1.z) / 2 + dx * bend], [p1.x, p1.z], Math.max(4, len / .8 | 0));
      ribbon(c, .9 + r() * .4, 'lane', 1.1, [.5, .48, .45], .55 + r() * .25, ++ei);
      const gauge = .3 + r() * .1, sh = (r() - .5) * .25;
      for (const side of [-1, 1]) ribbon(offset(c, side * gauge + sh), .1 + r() * .05, 'jack', 1.6, RUB, .35 + r() * .25, ++ei);
      if (r() < .5) ribbon(offset(c, (r() - .5) * .9), .08, 'jack', 1.6, RUB, .25 + r() * .2, ++ei);
    }
    // --- Tore innen: Schmutzfächer + Schuhabdrücke, außen Reifenabrieb an der Schwelle
    for (const sh of ['spot_shutter_1', 'spot_shutter_2', 'spot_shutter_3']) {
      const p = S[sh]?.p; if (!p) continue;
      quad(p.x - 1.35, p.z, 2.4, 2.6, -Math.PI / 2, 'smear', [.5, .45, .39], .75);
      quad(p.x - 1.1 + (r() - .5) * .4, p.z + (r() - .5) * 1.4, 1.1, 1.1, Math.PI / 2 + (r() - .5), 'prints', [.42, .38, .33], .7);
      quad(p.x - 2.6, p.z + (r() - .5) * 1.8, .9, .9, r() * 6.28, 'prints', [.45, .4, .35], .45);
      quad(p.x + 1.6, p.z + (r() - .5), 1.8, 2.2, Math.PI / 2, 'smear', [.55, .52, .48], .5);
    }
    // --- Ölflecken: Stapler, Lader, Packplätze, Mittelgang; Wasserränder unter Oberlichtern
    for (const sp of ['spot_forklift', 'spot_cart', 'spot_jack', 'spot_loader_1_1', 'spot_loader_2_1', 'spot_loader_3_1', 'spot_pack_1', 'spot_pack_2', 'spot_sorter']) {
      const p = S[sp]?.p; if (!p) continue;
      for (let k = sp === 'spot_forklift' ? 3 : 1; k > 0; k--) quad(p.x + (r() - .5) * 1.6, p.z + (r() - .5) * 1.6, .25 + r() * .5, .25 + r() * .55, r() * 6.28, 'oil' + (r() * 4 | 0), OIL, .4 + r() * .3);
    }
    // --- Risse, Schmutzwolken, Wasserränder je Raum (freie Bodenstellen)
    const rooms = [[-15.6, -10.6, 15.6, 10.6, 14, 9, 4], [-35.8, -10.6, -16.6, 10.6, 9, 5, 3]];
    for (const [x0, z0, x1, z1, nc, no, nr] of rooms) {
      for (let k = 0, t = 0; k < nc && t < nc * 8; t++) { const [x, z] = inBox(x0, z0, x1, z1), s = 1 + r() * 1.3; if (quad(x, z, s * (.5 + r() * .4), s, r() * 6.28, pick(['crack0', 'crack1', 'crack2', 'crack3']), CRK, .6 + r() * .3)) k++; }
      for (let k = 0, t = 0; k < 5 && t < 40; t++) { const [x, z] = inBox(x0, z0, x1, z1), s = 2.5 + r() * 2.5; if (quad(x, z, .5, s, r() < .5 ? 0 : Math.PI / 2, 'hair', CRK, .45 + r() * .2)) k++; }
      for (let k = 0, t = 0; k < no && t < no * 8; t++) { const [x, z] = inBox(x0, z0, x1, z1), s = .2 + r() * .45; if (quad(x, z, s, s * (1 + r() * .6), r() * 6.28, 'oil' + (r() * 4 | 0), OIL, .3 + r() * .3)) k++; }
      for (let k = 0, t = 0; k < nr && t < nr * 8; t++) { const [x, z] = inBox(x0, z0, x1, z1), s = .8 + r() * 1.2; if (quad(x, z, s * .8, s, r() * 6.28, 'ring', [.62, .6, .56], .6)) k++; }
      // Schmutz an der Wandkante (Besen kommt da nicht hin), längs je Wand
      for (const [ax, az, bx, bz, ang] of [[x0, z0, x1, z0, 0], [x0, z1, x1, z1, 0], [x0, z0, x0, z1, Math.PI / 2], [x1, z0, x1, z1, Math.PI / 2]]) {
        const len = Math.hypot(bx - ax, bz - az);
        for (let s = r() * 2; s < len; s += 1.8 + r() * 2.6) {
          const f = s / len, inX = ang ? (ax === x0 ? .28 : -.28) : 0, inZ = ang ? 0 : (az === z0 ? .28 : -.28);
          quad(ax + (bx - ax) * f + inX, az + (bz - az) * f + inZ, .55 + r() * .4, 1.4 + r() * 2, ang, 'blotch', DIRT, .55 + r() * .3);
        }
      }
    }
    // --- Labor (Epoxidboden): Verschüttetes, Ränder, Schuhabdrücke an der Tür
    { const L = a.lab?.inner, b = L && !L.isEmpty() ? [L.min.x + .4, L.min.z + .4, L.max.x - .4, L.max.z - .4] : [-47.7, -3.7, -39.4, 3.7];
      for (let k = 0, t = 0; k < 6 && t < 60; t++) { const [x, z] = inBox(...b), s = .4 + r() * .6; if (quad(x, z, s * .6, s, r() * 6.28, pick(['spill', 'ring', 'ring']), pick([[.72, .78, .5], [.7, .62, .74], [.66, .7, .72]]), .45 + r() * .2)) k++; }
      for (let k = 0, t = 0; k < 2 && t < 30; t++) { const [x, z] = inBox(...b); if (quad(x, z, .9, 2.2, r() * 6.28, 'hair', CRK, .35)) k++; }
      const d = S.spot_lab_door?.p; if (d) quad(d.x - 1.4, d.z, 1, 1, r() * 6.28, 'prints', [.5, .5, .46], .5); }
    // --- Hof: Kaugummi an der Schlange/Ladentür, Schmutz an der Torschwelle außen
    const yardSpots = ['spot_shop_queue_1', 'spot_shop_queue_2', 'spot_shop_queue_3', 'spot_shop_queue_4', 'spot_shop_door', 'spot_shop_window', 'spot_gate'].map(n => S[n]?.p).filter(Boolean);
    for (const p of yardSpots) for (let k = 0; k < 2; k++) quad(p.x + (r() - .5) * 1.6, p.z + (r() - .5) * 1.4, .5, .5, r() * 6.28, r() < .5 ? 'gum' : 'gum2', [.2, .2, .21], .8, { loose: true });
    for (let k = 0; k < 14; k++) { const [x, z] = inBox(17.5, -14, 40, 18); quad(x, z, .5, .5, r() * 6.28, 'gum2', [.22, .22, .23], .75, { loose: true }); }
    for (let k = 0; k < 6; k++) { const [x, z] = inBox(18, -14, 40, 16), s = 2 + r() * 2.5; quad(x, z, s * .7, s, r() * 6.28, 'blotch', [.55, .54, .52], .5); }

    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); geo.setAttribute('aTint', new THREE.Float32BufferAttribute(C, 4));
    geo.setIndex(I); geo.computeBoundingSphere();
    const mat = new THREE.ShaderMaterial({
      name: 'sf_decal',
      uniforms: { tAtlas: { value: atlas() }, uGam: { value: 1 }, uK: { value: 1 }, uFar: { value: new THREE.Vector2(38, 85) } },
      vertexShader: /* glsl */`attribute vec4 aTint; varying vec2 vUv; varying vec4 vT; varying float vD;
        void main() { vUv = uv; vT = aTint; vec4 mv = modelViewMatrix * vec4(position, 1.); vD = -mv.z; gl_Position = projectionMatrix * mv; }`,
      fragmentShader: /* glsl */`uniform sampler2D tAtlas; uniform float uGam, uK; uniform vec2 uFar; varying vec2 vUv; varying vec4 vT; varying float vD;
        void main() { float a = min(1., texture2D(tAtlas, vUv).r * vT.a * uK) * (1. - smoothstep(uFar.x, uFar.y, vD)); if (a < .004) discard;
          gl_FragColor = vec4(pow(mix(vec3(1.), vT.rgb, a), vec3(uGam)), 1.); }`,
      transparent: true, depthWrite: false, toneMapped: false, fog: false,
      blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.DstColorFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4,
    });
    const mesh = this.decals = new THREE.Mesh(geo, mat); mesh.name = 'sf_decals'; mesh.renderOrder = -2; mesh.frustumCulled = false; mesh.userData.noAO = true; mesh.matrixAutoUpdate = false;
    a.scene.add(mesh);
    this._buildButts(floor, r, yardSpots);
    this.stats = { quads: placed, rejected, tris: I.length / 3, byTile, why };
  }
  // Zigarettenkippen: winzige Zylinder (Filter, Papier, Asche), liegend, eine Instanz-Mesh
  _buildButts(floor, r, spots) {
    const g = new THREE.CylinderGeometry(.0042, .0042, .03, 6, 3, false); g.rotateZ(Math.PI / 2);
    const pos = g.attributes.position, col = new Float32Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), c = x > .004 ? [.8, .45, .2] : x < -.012 ? [.35, .33, .31] : [.9, .88, .84]; col.set(c, i * 3); }
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
    const pts = [];
    const fire = this.app.world.spots.light_fire_yard?.p;
    for (const p of [...spots, ...(fire ? [fire, fire] : [])]) for (let k = 0; k < 5; k++) pts.push([p.x + (r() - .5) * 2.2, p.z + (r() - .5) * 2.2]);
    for (const z of [6, 0, -6]) for (let k = 0; k < 3; k++) pts.push([16.9 + r() * 1.4, z + (r() - .5) * 3]);
    const m = new THREE.MeshStandardMaterial({ name: 'sf_butt', vertexColors: true, roughness: .85 });
    const mesh = this.butts = new THREE.InstancedMesh(g, m, pts.length), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler();
    let n = 0;
    for (const [x, z] of pts) { const h = floor(x, z); if (!FLOOR.has(h.mat)) continue; e.set(0, r() * 6.28, 0); q.setFromEuler(e); M.compose(new THREE.Vector3(x, h.y + .0042, z), q, new THREE.Vector3(1, 1, .6 + r() * .4)); mesh.setMatrixAt(n++, M); }
    mesh.count = n; mesh.userData.noAO = true; mesh.castShadow = false; mesh.receiveShadow = true; mesh.name = 'sf_butts';
    mesh.computeBoundingSphere?.(); this.app.scene.add(mesh);
  }
}
