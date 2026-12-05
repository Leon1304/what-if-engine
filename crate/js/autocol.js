// Fehlende Hitboxen ergänzen (Leon 03.12.2026: „jedes Objekt soll eine Hitbox haben“).
// Die Blender-Modelle bringen ihre Kollision als col-Quader mit; bei manchen Teilen fehlen sie (Grow-Zelte, Spinde, Poller, Fässer, Deko,
// Zaun-Oberkanten über der col-Höhe). Beim Laden wird jede statische Vorlage einmal geprüft: die sichtbaren Meshes werden in zusammenhängende
// Stücke zerlegt (gleiche Eckpunktlage = verbunden; Blender fügt Objekte je Material zusammen), jedes Stück in Greifhöhe, dessen Eckpunkte
// zu weniger als 55 % in 0,12 m Nähe einer vorhandenen col liegen, bekommt einen eigenen Quader (um die Hochachse gedreht, kleinste Fläche) –
// außer das Stück füllt seinen Quader schlecht aus (Oberfläche < 30 % der Quaderoberfläche, nicht dünn: Gestelle, L-Formen; sonst sperrte
// der Quader sichtbaren Leerraum für Zielstrahl, Ware und Spieler).
// Die Quader werden als unsichtbare col-Meshes in die Vorlage gehängt (unter das bewegliche Teil, falls es zu einem gehört) – alle
// vorhandenen Wege (colBoxes, colSplit) übernehmen sie ohne Änderung.
// Ausgenommen: Ware (eigene Körper), bewegliche Behälter (Kiste, Sammelkiste, Palette, Holzkiste), Figuren, Fahrzeuge, Verkehr,
// Durchsichtiges, Licht/Neon/Schilder/Folien/Pflanzen, flache Teile (< 0,12 m hoch), sehr große Stücke (Wände/Böden haben col),
// alles, was erst über 2,0 m beginnt oder unter 0,12 m endet.
import * as THREE from 'three';

const SKIP_FILE = new Set(['weapons', 'mods', 'labgoods', 'people', 'staff', 'traffic', 'hands', 'vehicles', 'events', 'cars']);   // cars: Luxusautos bringen eigene col-Quader mit (cars.js)   // events: Kostüm-Zubehör der Besucher, Ereignis-Fahrzeuge
const SKIP_ROOT = /^(w_|kit_|mod_|mag_|vest_|clean_|ammo_|x_|t_|case_|p_tote|p_pallet|wcrate_|belt_rig|veh_|v_|ev_|acc_|p_truck|vault)/;   // vault/vault_door: Waffenraum mit eigenen Kollisionsgruppen (Käfig, Schränke, Haken)
export const SKIP_MAT = /(glass|film|neon|glow|light|lamp|led|beam|ray|ivy|leaf|weed|grass|bark|tarp|foil|curtain|strip|banner|sign|poster|paper|label|ink|cable|wire|chain|rope|decal|grime|dirt|stain|mist|ember|fire|smoke|screen|lcd|cash|sticker|tape|flamingo)/i;
const NEAR = .12, MIN_FILL = .3, MIN_COVER = .55, MAX_SIDE = 3.2, MIN_H = .12, TOP_MIN = .12, BOT_MAX = 2.0;
const _v = new THREE.Vector3(), _l = new THREE.Vector3(), _m = new THREE.Matrix4();

const isCol = o => !!(o.userData && (o.userData.col || /col(_?\d+)?$/.test(o.name)));
const partOf = (o, r) => { for (let p = o.parent; p && p !== r; p = p.parent) if (p.userData?.part) return p; return r; };

// zusammenhängende Stücke eines Meshes (Union-Find über Dreiecke, Eckpunkte nach Lage auf 1 mm verschmolzen) → Listen von Eckpunkt-Indizes
function pieces(geo) {
  const pos = geo.attributes.position, n = pos.count, par = new Int32Array(n);
  for (let i = 0; i < n; i++) par[i] = i;
  const find = i => { while (par[i] !== i) { par[i] = par[par[i]]; i = par[i]; } return i; };
  const uni = (a, b) => { a = find(a); b = find(b); if (a !== b) par[a] = b; };
  const key = new Map();
  for (let i = 0; i < n; i++) { const k = Math.round(pos.getX(i) * 1e3) + ',' + Math.round(pos.getY(i) * 1e3) + ',' + Math.round(pos.getZ(i) * 1e3); const j = key.get(k); if (j == null) key.set(k, i); else uni(i, j); }
  const idx = geo.index;
  if (idx) for (let t = 0; t + 2 < idx.count; t += 3) { const a = idx.getX(t); uni(a, idx.getX(t + 1)); uni(a, idx.getX(t + 2)); }
  else for (let t = 0; t + 2 < n; t += 3) { uni(t, t + 1); uni(t, t + 2); }
  const groups = new Map();
  for (let i = 0; i < n; i++) { const r = find(i); let g = groups.get(r); if (!g) groups.set(r, g = []); g.push(i); }
  return [...groups.values()];
}
// Dreiecksfläche eines Stücks (Wurzelraum); ids = Eckpunkte des Stücks
function surf(geo, ids, M) {
  const set = new Set(ids), pos = geo.attributes.position, idx = geo.index, a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(); let A = 0;
  const n = idx ? idx.count : pos.count;
  for (let t = 0; t + 2 < n; t += 3) {
    const i = idx ? idx.getX(t) : t; if (!set.has(i)) continue;
    const j = idx ? idx.getX(t + 1) : t + 1, k = idx ? idx.getX(t + 2) : t + 2;
    a.fromBufferAttribute(pos, i).applyMatrix4(M); b.fromBufferAttribute(pos, j).applyMatrix4(M); c.fromBufferAttribute(pos, k).applyMatrix4(M);
    A += b.sub(a).cross(c.sub(a)).length() / 2;
  }
  return A;
}
// Abstand eines Punkts (Wurzelraum) zu den col-Quadern {inv, h}
function nearCol(p, cols) {
  for (const C of cols) { _l.copy(p).applyMatrix4(C.inv); const dx = Math.max(0, Math.abs(_l.x) - C.h.x), dy = Math.max(0, Math.abs(_l.y) - C.h.y), dz = Math.max(0, Math.abs(_l.z) - C.h.z); if (dx * dx + dy * dy + dz * dz < NEAR * NEAR) return true; }
  return false;
}
// kleinster um die Hochachse gedrehter Quader um die Punkte (Wurzelraum)
function fitBox(pts) {
  let best = null;
  for (let a = 0; a < 90; a += 7.5) {
    const r = a * Math.PI / 180, c = Math.cos(r), s = Math.sin(r);
    let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (const p of pts) { const x = p.x * c + p.z * s, z = -p.x * s + p.z * c; x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y); }
    const area = (x1 - x0) * (z1 - z0); if (!best || area < best.area - 1e-6) best = { area, r, x0, x1, z0, z1, y0, y1 };
  }
  const b = best, cx = (b.x0 + b.x1) / 2, cz = (b.z0 + b.z1) / 2, c = Math.cos(b.r), s = Math.sin(b.r);
  return { c: new THREE.Vector3(cx * c - cz * s, (b.y0 + b.y1) / 2, cx * s + cz * c), h: new THREE.Vector3((b.x1 - b.x0) / 2, (b.y1 - b.y0) / 2, (b.z1 - b.z0) / 2), yaw: -b.r };
}

// r: Wurzel einer Vorlage (matrixWorld aktuell). Rückgabe: Zahl ergänzter Quader
export function autoCols(r, file) {
  if (SKIP_FILE.has(file) || SKIP_ROOT.test(r.name) || r.userData?.noAutoCol) return 0;
  const inv = new THREE.Matrix4().copy(r.matrixWorld).invert(), cols = [], meshes = [];
  r.traverse(o => {
    if (!o.isMesh) return;
    if (isCol(o)) { o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox, M = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3(); M.decompose(p, q, s);
      const c = bb.getCenter(new THREE.Vector3()).multiply(s).applyQuaternion(q).add(p), h = bb.getSize(new THREE.Vector3()).multiply(s).multiplyScalar(.5);
      cols.push({ inv: new THREE.Matrix4().compose(c, q, new THREE.Vector3(1, 1, 1)).invert(), h: new THREE.Vector3(Math.abs(h.x), Math.abs(h.y), Math.abs(h.z)) }); return; }
    for (let p = o; p && p !== r; p = p.parent) if (isCol(p) || p.userData?.noAutoCol) return;
    const mat = Array.isArray(o.material) ? o.material[0] : o.material;
    if (!mat || mat.transparent || (mat.opacity ?? 1) < 1 || SKIP_MAT.test(mat.name || '')) return;
    meshes.push(o);
  });
  let n = 0;
  for (const o of meshes) {
    const M = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), pos = o.geometry.attributes.position;
    for (const ids of pieces(o.geometry)) {
      const pts = ids.map(i => new THREE.Vector3().fromBufferAttribute(pos, i).applyMatrix4(M));
      let y0 = 1e9, y1 = -1e9, x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9;
      for (const p of pts) { y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y); x0 = Math.min(x0, p.x); x1 = Math.max(x1, p.x); z0 = Math.min(z0, p.z); z1 = Math.max(z1, p.z); }
      if (y1 - y0 < MIN_H || y1 < TOP_MIN || y0 > BOT_MAX || Math.max(x1 - x0, z1 - z0) > MAX_SIDE || Math.max(x1 - x0, z1 - z0) < .06) continue;
      const step = Math.max(1, Math.floor(pts.length / 400)); let tot = 0, cov = 0;
      for (let i = 0; i < pts.length; i += step) { tot++; if (nearCol(pts[i], cols)) cov++; }
      if (cov / tot >= MIN_COVER) continue;
      const B = fitBox(pts.filter(p => p.y <= BOT_MAX + .4));
      const fill = surf(o.geometry, ids, M) / (8 * (B.h.x * B.h.y + B.h.y * B.h.z + B.h.x * B.h.z) + 1e-9);   // Oberfläche Stück / Quader
      if (fill < MIN_FILL && Math.min(B.h.x, B.h.y, B.h.z) * 2 > .06) continue;   // hohles/sperriges Stück (Gestell, L-Form): Quader würde Leerraum sperren
      const host = partOf(o, r), toHost = new THREE.Matrix4().copy(host.matrixWorld).invert().multiply(r.matrixWorld);
      const q = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), B.yaw), W = new THREE.Matrix4().compose(B.c, q, new THREE.Vector3(1, 1, 1)).premultiply(toHost);
      const col = new THREE.Mesh(new THREE.BoxGeometry(Math.max(.02, B.h.x * 2), Math.max(.02, B.h.y * 2), Math.max(.02, B.h.z * 2)), new THREE.MeshBasicMaterial());
      col.name = 'autocol'; col.userData.col = true; col.userData.auto = true; col.userData.fill = fill; col.visible = false;
      W.decompose(col.position, col.quaternion, col.scale); host.add(col); col.updateMatrixWorld(true);
      cols.push({ inv: new THREE.Matrix4().compose(B.c, q, new THREE.Vector3(1, 1, 1)).invert(), h: B.h.clone() });   // weitere Stücke darin gelten als abgedeckt
      n++;
    }
  }
  return n;
}
