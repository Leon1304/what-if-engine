// Lädt die Blender-GLBs (assets/*.glb) und macht daraus Bausteine fürs Spiel:
//  - tpl(name): Vorlage (Object3D) eines Wurzelobjekts (w_falcon, mod_reddot, p_rack, hall …) mit Marken und col-Quadern
//  - kind(key, mods): Darstellung einer Ware als Gruppen {geometry, material} (zusammengeführt je Material, für InstancedMesh)
//    plus Kollisionsquader (lokal) für Rapier. Waffe + Mods werden an den Marken m_* zusammengesetzt.
// Fehlt ein Modell (GLB noch nicht gebaut), gibt es einen farbigen Ersatzquader, damit das Spiel trotzdem läuft.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';   // GLBs sind mit EXT_meshopt_compression gepackt (tools/compress.mjs)
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { kindOf, MODS, WEAPONS, setWeaponParts, STYLE_SURF } from './data.js';
import { autoCols } from './autocol.js';   // fehlende Hitboxen statischer Modelle ergänzen

const FILES = ['hall', 'props', 'weapons', 'mods', 'auto', 'hall2', 'vehicles', 'staff', 'bench', 'decor', 'lab', 'labkit', 'labgoods', 'shop', 'people', 'traffic', 'hands', 'woodcrate', 'recycle', 'vault', 'events', 'events_hall', 'defense', 'hdecor', 'consume', 'estate'];   // bench/decor/lab*/shop/people/traffic/hands dürfen (noch) fehlen · defense: Magazine, Westen, Putzzeug, Müllcontainer, Waschbecken, Gürtel (b_defense.py) · hdecor: Deko zum Aufstellen (b_hdecor.py) · consume: Automaten, Kaffee, Dart … (b_consume.py) · estate: Grundstück Süd, Garage, Lounge, Wachhaus (b_estate.py, estate.js)
const roots = new Map();          // Name → Object3D (Wurzel aus dem GLB)
const mats = new Map();           // Palettenname → gemeinsames Material
const kinds = new Map();          // 'w:falcon|reddot,supp_r' → Darstellung
export const missing = new Set();
export let autoColStats = null;   // {n: ergänzte Quader, ms}

// ---------- Materialien: eines je Palettenname, Vertexfarben (AO) immer an ----------
export function material(src) {
  const name = src?.name || 'default';
  if (mats.has(name)) return mats.get(name);
  const m = new THREE.MeshStandardMaterial({ name, vertexColors: true });
  if (src) {
    m.color.copy(src.color); m.roughness = src.roughness; m.metalness = Math.min(src.metalness, .85);
    if (src.emissive && (src.emissive.r + src.emissive.g + src.emissive.b) > 0) { m.emissive.copy(src.emissive); m.emissiveIntensity = src.emissiveIntensity ?? 1; }
    if (src.transparent || src.opacity < 1 || name === 'glass') { m.transparent = true; m.opacity = Math.min(src.opacity ?? .35, .45); m.depthWrite = false; }
  }
  // klarer (Leon 05.12.2026 „was weiter weg ist, scharf“): Deckkraft .3 → .12, Spiegelung 1,5 → 0,8 – durch Büro-/Hallenfenster lag sonst ein Grauschleier
  if (name === 'glass') { m.transparent = true; m.opacity = .12; m.depthWrite = false; m.roughness = .05; m.metalness = 0; m.envMapIntensity = .8; }
  if (name === 'lab_film') { m.transparent = true; m.opacity = .26; m.depthWrite = false; m.roughness = .12; m.metalness = 0; m.envMapIntensity = 1.8; }   // Klarsichtfolie der Drogenpäckchen
  mats.set(name, m); return m;
}
// Lightmap-Materialien (gi.js): Klon je Palettenmaterial UND Datei, weil jede GLB ihren eigenen Lightmap-Atlas hat.
// Gleicher Name wie das Original (Namensabfragen anderer Module greifen weiter), userData.gi = Datei. gi.js setzt lightMap/-Intensity.
const giMats = new Map();
const giAble = m => !m.transparent && !(m.emissive && m.emissive.getHex()) && m.isMeshStandardMaterial;
export function giMat(base, file) {
  const k = file + '|' + base.name; if (giMats.has(k)) return giMats.get(k);
  const m = base.clone(); m.userData = { gi: file }; giMats.set(k, m); return m;
}
// Gestaltbare Flächen (custom.js, data.js STYLE_SURF): Teilstücke wie hall_shell_tin_red bekommen einen eigenen Klon je Bereich und Platz,
// damit sich beim Umfärben nur die Halle ändert (Hof/Nachbarhäuser teilen sonst dasselbe Palettenmaterial). Name bleibt (Namensabfragen
// in surface.js/light.js greifen weiter); Lightmap-Klone landen wie die Originale in giMats (gi.js setzt die Lightmap auch auf ihnen).
const styleSets = new Map();   // 'hall.wall' → Set(Material)
function styleTag(o, name) {
  for (const area in STYLE_SURF) for (const slot in STYLE_SURF[area]) { const [re, names] = STYLE_SURF[area][slot]; if (names.includes(name) && re.test(o.name)) return area + '.' + slot; }
  return null;
}
function styleMat(base, tag) {
  const k = 'style:' + tag + '|' + (base.userData?.gi || '') + '|' + base.name;
  let m = giMats.get(k) || mats.get(k);
  if (!m) { m = base.clone(); m.userData = { ...base.userData, style: tag }; (base.userData?.gi ? giMats : mats).set(k, m); }
  if (!styleSets.has(tag)) styleSets.set(tag, new Set()); styleSets.get(tag).add(m); return m;
}
export const styleMaterials = tag => [...(styleSets.get(tag) || [])];
export const giMaterials = () => [...giMats.values()];
export const allMaterials = () => [...mats.values(), ...giMats.values()];
export function flatMat(name, hex, rough = .7, metal = 0) {
  if (mats.has(name)) return mats.get(name);
  const m = new THREE.MeshStandardMaterial({ name, color: hex, roughness: rough, metalness: metal, vertexColors: true }); mats.set(name, m);
  // Geometrie ohne Farb-Attribut (BoxGeometry: Beweiskiste der Polizei, Ersatzteile): ohne Vorgabe wäre die Vertexfarbe (0,0,0) → schwarz
  m.defaultAttributeValues = { color: [1, 1, 1] };
  return m;
}

const loaded = new Set();
export const isLoaded = f => loaded.has(f);
async function loadOne(loader, f) {
  const g = await loader.loadAsync(`assets/${f}.glb?v=${window.__CC_BUILD || 1}`);
  g.scene.updateMatrixWorld(true);
  for (const c of [...g.scene.children]) { roots.set(c.name, c); c.userData.file = f; }
  loaded.add(f); return [...g.scene.children];
}
// Nachladen bei Bedarf (Leon spielt meist ohne Luxusautos: cars.glb ~5,6 MB kommt erst mit der Garage, cars.js) → true = da
const lazy = new Map();
export function loadFile(f) {
  if (loaded.has(f)) return Promise.resolve(true);
  if (!lazy.has(f)) lazy.set(f, (async () => {
    try { const list = await loadOne(new GLTFLoader().setMeshoptDecoder(MeshoptDecoder), f); for (const r of list) { try { autoCols(r, f); } catch (e) { console.warn('[autocol]', r.name, e.message); } } return true; }
    catch (e) { console.warn('[assets] fehlt:', f, e.message); missing.add(f); return false; }
  })());
  return lazy.get(f);
}

export async function loadAll(onProgress) {
  const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder); let done = 0;
  await Promise.all(FILES.map(async f => {
    try { await loadOne(loader, f); } catch (e) { console.warn('[assets] fehlt:', f, e.message); missing.add(f); }
    onProgress?.(++done / FILES.length);
  }));
  // fehlende Hitboxen (autocol.js): einmal je statischer Vorlage, bevor irgendwer colBoxes() liest
  { const t0 = performance.now(); let n = 0; for (const r of roots.values()) { try { n += autoCols(r, r.userData.file); } catch (e) { console.warn('[autocol]', r.name, e.message); } }
    autoColStats = { n, ms: Math.round(performance.now() - t0) }; }
  // Einzelteile je Waffe aus den Modellen (Bausatz → lose Teile; data.partsOf)
  for (const wid of Object.keys(WEAPONS)) { const r = roots.get('w_' + wid); if (r) setWeaponParts(wid, r.children.filter(c => c.userData?.part && !isCol(c)).map(c => c.userData.part)); }
}
export const has = name => roots.has(name);
export const tpl = name => roots.get(name);
export const rootNames = () => [...roots.keys()];

// ---------- Geometrie-Helfer ----------
// Quantisierte Attribute (KHR_mesh_quantization) in Float32 umwandeln, damit Transformieren und Zusammenführen geht
function toFloat(geo, uv1 = false) {
  const g = new THREE.BufferGeometry();
  if (uv1) { const a = geo.getAttribute('uv1'), arr = new Float32Array(a.count * 2); for (let i = 0; i < a.count; i++) { arr[i * 2] = a.getX(i); arr[i * 2 + 1] = a.getY(i); } g.setAttribute('uv1', new THREE.BufferAttribute(arr, 2)); }   // Lightmap-UV (gi.js)
  for (const k of ['position', 'normal', 'color']) {
    const a = geo.getAttribute(k); if (!a) continue;
    const n = k === 'color' ? 3 : 3, arr = new Float32Array(a.count * n);
    for (let i = 0; i < a.count; i++) { arr[i * n] = a.getX(i); arr[i * n + 1] = a.getY(i); arr[i * n + 2] = a.getZ(i); }
    g.setAttribute(k, new THREE.BufferAttribute(arr, n));
  }
  if (!g.getAttribute('color')) g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(g.getAttribute('position').count * 3).fill(1), 3));
  if (!g.getAttribute('normal')) g.computeVertexNormals();
  if (geo.index) g.setIndex(Array.from(geo.index.array));
  else g.setIndex([...Array(g.getAttribute('position').count).keys()]);
  return g;
}
const fileOf = o => { for (let p = o; p; p = p.parent) if (p.userData?.file) return p.userData.file; return null; };
const isCol = o => !!(o.userData && (o.userData.col || /col(_?\d+)?$/.test(o.name)));   // GLTFLoader entfernt Punkte aus Namen → auf userData.col verlassen
const isMark = o => !o.isMesh && !o.isGroup && o.userData && !o.userData.pivot && (o.userData.mark || /^(m_|spot_|slot_|hook_|bed_|light_)/.test(o.name));

// Alle sichtbaren Meshes unter `node` relativ zu `base` (Matrix), gruppiert nach Material; `skip(o)` überspringt Teilbäume
function collect(node, base, out = new Map(), skip = null) {
  const inv = new THREE.Matrix4().copy(base.matrixWorld).invert(), m = new THREE.Matrix4();
  node.traverse(o => {
    if (!o.isMesh || isCol(o)) return;
    for (let p = o; p && p !== node; p = p.parent) { if (isCol(p) || (skip && skip(p))) return; }
    m.multiplyMatrices(inv, o.matrixWorld);
    let mat = material(Array.isArray(o.material) ? o.material[0] : o.material);
    // Lightmap-UV (TEXCOORD_1 aus tools/gi.mjs) → eigenes Material je Datei, sonst UV weglassen (gleiche Attribute zum Zusammenführen)
    const lm = !!o.geometry.getAttribute('uv1') && giAble(mat), file = lm ? fileOf(o) : null;
    if (file) mat = giMat(mat, file);
    const tag = styleTag(o, mat.name); if (tag) mat = styleMat(mat, tag);
    const g = toFloat(o.geometry, !!file); g.applyMatrix4(m);
    if (!out.has(mat)) out.set(mat, []); out.get(mat).push(g);
  });
  return out;
}
// Kollisionsquader (col) unter node relativ zu base: [{c:[x,y,z], h:[hx,hy,hz], q:[x,y,z,w]}]
export function colBoxes(node, base = node, skip = null) {   // skip(p): Teilbaum auslassen (z. B. Anbauwand)
  const inv = new THREE.Matrix4().copy(base.matrixWorld).invert(), out = [];
  node.traverse(o => {
    if (!o.isMesh || !isCol(o)) return;
    if (skip) for (let p = o; p && p !== node; p = p.parent) if (skip(p)) return;
    o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox;
    const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
    m.decompose(p, q, s);
    const c = bb.getCenter(new THREE.Vector3()).multiply(s).applyQuaternion(q).add(p), h = bb.getSize(new THREE.Vector3()).multiply(s).multiplyScalar(.5);
    out.push({ c: c.toArray(), h: [Math.abs(h.x), Math.abs(h.y), Math.abs(h.z)], q: q.toArray() });
  });
  return out;
}
// col-Quader getrennt nach beweglichen Teilen: {body: [...], parts: {lid: [...], door: [...]}} (Teil-Quader relativ zum Teil-Ursprung)
export function colSplit(name) {
  const r = roots.get(name), out = { body: [], parts: {} }; if (!r) return out;
  const partOf = o => { for (let p = o; p && p !== r; p = p.parent) if (p.userData?.part) return p; return null; };
  const tmp = new Map();
  r.traverse(o => { if (o.isMesh && isCol(o)) { const p = partOf(o); if (!tmp.has(p)) tmp.set(p, []); tmp.get(p).push(o); } });
  for (const [p, list] of tmp) {
    const base = p || r, boxes = [];
    for (const o of list) { const holder = new THREE.Group(); boxes.push(...colBoxesOf(o, base)); void holder; }
    if (p) out.parts[p.userData.part] = boxes; else out.body.push(...boxes);
  }
  return out;
}
function colBoxesOf(o, base) {
  const inv = new THREE.Matrix4().copy(base.matrixWorld).invert();
  o.geometry.computeBoundingBox(); const bb = o.geometry.boundingBox;
  const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
  m.decompose(p, q, s);
  const c = bb.getCenter(new THREE.Vector3()).multiply(s).applyQuaternion(q).add(p), h = bb.getSize(new THREE.Vector3()).multiply(s).multiplyScalar(.5);
  return [{ c: c.toArray(), h: [Math.abs(h.x), Math.abs(h.y), Math.abs(h.z)], q: q.toArray() }];
}
// Blender hängt bei gleichen Namen .001 an (GLTFLoader macht daraus 001) → abschneiden
// GLTFLoader macht doppelte Knotennamen eindeutig (m_optic → m_optic_5): Waffen-Halterungen wieder auf den Grundnamen (sonst fehlen die Mods am Modell)
export const markName = n => n.replace(/\.?0\d\d$/, '').replace(/^(m_(?:optic|muzzle|under|side|mag))_\d+$/, '$1');
// Marken (Empties) relativ zu base: name → {p: Vector3, q: Quaternion, ud}
export function marks(node, base = node) {
  const inv = new THREE.Matrix4().copy(base.matrixWorld).invert(), out = {};
  node.traverse(o => {
    if (!isMark(o)) return;
    const m = new THREE.Matrix4().multiplyMatrices(inv, o.matrixWorld), p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
    m.decompose(p, q, s); out[markName(o.name)] = { p, q, ud: o.userData };
  });
  return out;
}
function merged(groups) {
  const out = [];
  for (const [mat, gs] of groups) { const g = gs.length > 1 ? mergeGeometries(gs, false) : gs[0]; g.computeBoundingSphere(); out.push({ geometry: g, material: mat }); }
  return out;
}
// Statisches Objekt (Halle, Möbel): zusammengeführte Meshes je Material als Group
export function staticGroup(name, skip = null) {   // skip(p): Teilbaum auslassen
  const r = roots.get(name); if (!r) return null;
  const grp = new THREE.Group(); grp.name = name;
  for (const { geometry, material: m } of merged(collect(r, r, new Map(), skip))) {
    const mesh = new THREE.Mesh(geometry, m); mesh.castShadow = !m.transparent && !m.emissive?.getHex(); mesh.receiveShadow = true; grp.add(mesh);
  }
  return grp;
}
// Bewegliches Teil (Deckel, Tür, Rad …) separat: alle Nachkommen mit userData.part === part
export function partNodes(name) {
  const r = roots.get(name), out = {}; if (!r) return out;
  r.traverse(o => { if (o !== r && o.userData?.part && !out[o.userData.part + (o.userData.part === 'wheel' ? o.name : '')]) out[o.userData.part === 'wheel' ? 'wheel:' + o.name : o.userData.part] = o; });
  return out;
}
// Group aus einem Teilbaum (z. B. Deckel), Ursprung = Drehpunkt des Teils
// own = true: verschachtelte Teile (z. B. Roboterarm-Glieder) weglassen, nur das Teil selbst
export function nodeGroup(node, own = false) {
  const grp = new THREE.Group();
  for (const { geometry, material: m } of merged(collect(node, node, new Map(), own ? (p => !!p.userData?.part) : null))) { const mesh = new THREE.Mesh(geometry, m); mesh.castShadow = true; mesh.receiveShadow = true; grp.add(mesh); }
  return grp;
}
// Statische Gruppe ohne bewegliche Teile (die setzt das Spiel einzeln ein)
export function bodyGroup(name) {
  const r = roots.get(name); if (!r) return null;
  const grp = new THREE.Group(); grp.name = name;
  for (const { geometry, material: m } of merged(collect(r, r, new Map(), p => p !== r && !!p.userData?.part))) {
    const mesh = new THREE.Mesh(geometry, m); mesh.castShadow = !m.transparent; mesh.receiveShadow = true; grp.add(mesh);
  }
  return grp;
}

// ---------- Ware ----------
const FALLBACK = { w: 0x2a2c2f, k: 0xb98a55, m: 0x1d1f21, a: 0x4f5a3a, g: 0x26282b, v: 0x4a5236, c: 0x2f6fb0 };
export const kindId = (key, mods = []) => mods.length ? key + '|' + [...mods].sort().join(',') : key;
// Fach-Etikett/Sortierung: alle Einzelteile einer Waffe gehören in ein Fach ('p:<wid>'), sonst wie kindId
export const slotKind = (key, mods = []) => key.startsWith('p:') ? 'p:' + key.slice(2).split('.')[0] : kindId(key, mods);

export function kind(key, mods = []) {
  const id = kindId(key, mods); if (kinds.has(id)) return kinds.get(id);
  const k = kindOf(key), groups = new Map(); let boxes = [], mk = {}, rootName;
  if (k.t === 'w') rootName = 'w_' + k.id; else if (k.t === 'p') rootName = 'w_' + k.wid; else if (k.t === 'k') rootName = 'kit_' + k.tray; else if (k.t === 'e') rootName = 'kit_' + k.id;
  else if (k.t === 'm') rootName = 'mod_' + k.id; else if (k.t === 'g') rootName = 'mag_' + k.id; else if (k.t === 'v') rootName = 'vest_' + k.id; else if (k.t === 'c') rootName = 'clean_' + k.id; else if (k.t === 'f') rootName = 'food_' + k.id; else if (k.t === 'r') rootName = 'refill_' + k.id;   /* Konsumgüter/Nachfüllsets (consume.glb) */ else if (k.ev) rootName = k.t + '_' + k.id;   /* Ereignis-Ware (events_hall.glb: x_rubberchicken, t_bucket) */ else if (k.lab) rootName = labRoot(k); else rootName = 'ammo_' + k.id;
  const r = roots.get(rootName);
  if (r) {
    mk = marks(r);
    const swapMag = k.t === 'w' && mods.some(m => MODS[m].slot === 'mag');
    // fest montierte Mündung (Feuerdämpfer/Bremse, Mesh mit userData.mdev unter dem Lauf) weicht jedem Mündungsaufsatz; m_muzzle sitzt am Laufende
    const noDev = k.t === 'w' && mods.some(m => MODS[m].slot === 'muzzle');
    const skipW = (swapMag || noDev) ? (p => (swapMag && p.userData?.part === 'mag') || (noDev && isDev(p))) : null;
    if (k.t === 'p') { const node = r.children.find(c => c.userData?.part === k.part && !isCol(c)); if (node) collect(node, r, groups); }   // nur dieses Teil (Lage wie in der Waffe)
    else collect(r, r, groups, k.t === 'a' ? (p => p.userData?.part === 'inner') : skipW);   // Munition: Innenleben (Einsatz, Löcher) nur in der offenen Darstellung (ammobox.js)
    if (k.t === 'w') {
      // Bauteil-Quader als Kollisionsform (Bounding Box je Teil)
      r.updateMatrixWorld(true);
      const inv = new THREE.Matrix4().copy(r.matrixWorld).invert();
      r.traverse(o => {
        if (o === r || isCol(o) || isMark(o)) return;
        if (!o.userData?.part || (swapMag && o.userData.part === 'mag')) return;
        const bb = new THREE.Box3(); o.updateMatrixWorld(true);
        o.traverse(m => { if (m.isMesh && !isCol(m) && !(noDev && devBelow(m, o))) { m.geometry.computeBoundingBox(); bb.union(m.geometry.boundingBox.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(inv, m.matrixWorld))); } });
        if (!bb.isEmpty()) boxFrom(bb, boxes);
      });
      // Mods an die Marken setzen
      for (const mid of mods) {
        const slot = MODS[mid].slot, at = mk['m_' + slot], mr = modRoot(mid, at); if (!mr || !at) continue;
        const holder = new THREE.Object3D(); holder.position.copy(at.p); holder.quaternion.copy(at.q); holder.updateMatrixWorld(true);
        const mm = new THREE.Matrix4().copy(holder.matrix).multiply(new THREE.Matrix4().copy(mr.matrixWorld).invert());
        const sub = collect(mr, mr);
        for (const [mat, gs] of sub) { for (const g of gs) g.applyMatrix4(holder.matrix); if (!groups.has(mat)) groups.set(mat, []); groups.get(mat).push(...gs); }
        const bb = new THREE.Box3(); for (const gs of sub.values()) for (const g of gs) { g.computeBoundingBox(); bb.union(g.boundingBox); }
        if (!bb.isEmpty()) boxFrom(bb, boxes);
        void mm;
      }
    } else if (k.t !== 'p') {
      boxes = colBoxes(r);
    }
  } else {
    missing.add(rootName);
    if (k.lab) labFallback(k, groups);
    else { const box = new THREE.BoxGeometry(k.L, k.H, k.D); const g = toFloat(box); groups.set(flatMat('fallback_' + k.t, FALLBACK[k.t]), [g]); }
  }
  if ((k.t === 'k' || k.t === 'e') && mk.m_label) trayLabel(k, mk.m_label, groups);   // Etikett oben auf dem Deckel
  const parts = merged(groups);
  const bb = new THREE.Box3(); for (const p of parts) { p.geometry.computeBoundingBox(); bb.union(p.geometry.boundingBox); }
  if (!boxes.length) boxFrom(bb, boxes);
  const K = { id, key, mods: [...mods].sort(), parts, boxes, bbox: bb, size: bb.getSize(new THREE.Vector3()), center: bb.getCenter(new THREE.Vector3()), marks: mk, t: k.t, info: k };
  kinds.set(id, K); return K;
}
// Modell eines Aufsatzes an einer Halterung: Marken-Prop var wählt eine Variante (m_mag der Viper: var = 'long' → mod_extmag_p_long), sonst mod_<id>
export const modRoot = (mid, at) => (at?.ud?.var && roots.get('mod_' + mid + '_' + at.ud.var)) || roots.get('mod_' + mid);
// fest montierte Mündung einer Waffe (b_weapons.py: Mesh w_<id>.mdev als Kind des Laufs)
export const isDev = o => !!o.userData?.mdev;
const devBelow = (m, top) => { for (let p = m; p && p !== top; p = p.parent) if (isDev(p)) return true; return false; };
// Tablett-Etikett (Teilesatz: Waffenname + Klasse; Leergut: gelb-schwarz „EMPTY · RETURN“) als Canvas-Textur auf dem Deckel
const _labelMats = new Map();
export function trayLabelMat(k) {
  const key = k.t === 'e' ? 'e' : k.id; if (_labelMats.has(key)) return _labelMats.get(key);
  const cv = document.createElement('canvas'); cv.width = 512; cv.height = 300; const g = cv.getContext('2d');
  if (k.t === 'e') {
    g.fillStyle = '#f2c230'; g.fillRect(0, 0, 512, 300);
    g.save(); g.beginPath(); g.rect(0, 0, 512, 300); g.clip(); g.fillStyle = '#1d1d1f';
    for (let x = -300; x < 600; x += 70) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 35, 0); g.lineTo(x + 35 - 60, 60); g.lineTo(x - 60, 60); g.fill(); g.beginPath(); g.moveTo(x, 240); g.lineTo(x + 35, 240); g.lineTo(x + 35 - 60, 300); g.lineTo(x - 60, 300); g.fill(); }
    g.restore(); g.fillStyle = '#1d1d1f'; g.textAlign = 'center'; g.font = 'bold 84px Impact, "Arial Narrow", sans-serif'; g.fillText('EMPTY', 256, 160);
    g.font = 'bold 40px Impact, "Arial Narrow", sans-serif'; g.fillText('RETURN  ·  LEERGUT', 256, 214);
  } else {
    const w = WEAPONS[k.id];
    g.fillStyle = '#efe9dc'; g.fillRect(0, 0, 512, 300); g.fillStyle = '#1d1d1f'; g.fillRect(0, 0, 512, 70);
    g.fillStyle = '#e2862a'; g.fillRect(0, 70, 512, 10);
    g.fillStyle = '#efe9dc'; g.textAlign = 'left'; g.font = 'bold 46px Impact, "Arial Narrow", sans-serif'; g.fillText('C&C  PARTS KIT', 22, 52);
    g.fillStyle = '#1d1d1f'; let fs = 92; g.font = `bold ${fs}px Impact, "Arial Narrow", sans-serif`;
    while (g.measureText(w.name.toUpperCase()).width > 470 && fs > 40) { fs -= 4; g.font = `bold ${fs}px Impact, "Arial Narrow", sans-serif`; }
    g.fillText(w.name.toUpperCase(), 22, 178);
    g.font = '600 34px "Barlow Condensed", "Arial Narrow", sans-serif'; g.fillStyle = '#4a4a4a'; g.fillText(w.cls.toUpperCase() + '  ·  ' + (w.ammo || '').toUpperCase(), 22, 232);
    for (let i = 0; i < 34; i++) { g.fillStyle = '#1d1d1f'; g.fillRect(300 + i * 6, 250, i % 3 ? 2 : 4, 34); }
  }
  const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = THREE.Texture.DEFAULT_ANISOTROPY;
  const m = new THREE.MeshStandardMaterial({ map: tex, roughness: .75, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2 }); m.name = 'tray_label_' + key;
  _labelMats.set(key, m); return m;
}
function trayLabel(k, at, groups) {
  const w = +(at.ud?.w || .24), d = +(at.ud?.d || .14), geo = new THREE.PlaneGeometry(w, d);
  geo.rotateX(-Math.PI / 2); geo.translate(at.p.x, at.p.y + .0008, at.p.z);
  const g = toFloat(geo), m = trayLabelMat(k); if (!groups.has(m)) groups.set(m, []); groups.get(m).push(g);
}
// Labor-Waren (i:/b:/d:, labgoods.glb): Wurzel lab_<t>_<id> bzw. lab_<id> (Zutaten/Zwischenprodukte), Ware auch lab_d_<id>
function labRoot(k) {
  const c = [`lab_${k.t}_${k.id}`, k.t === 'd' ? `lab_${k.id}` : null, k.t !== 'd' ? `lab_${k.id}` : null, k.t === 'b' ? `lab_batch_${k.id}` : null].filter(Boolean);
  return c.find(n => roots.has(n)) || c[0];
}
// Ersatzform (labgoods.glb fehlt): kleine farbige Form je Art, Ursprung Mitte Unterseite
const LAB_COL = { seeds: 0x6a8f3a, fert: 0x3f7d4a, reag_a: 0x2f6fd0, reag_b: 0x7b8590, cat: 0xd9d2c2, base: 0xf2f0ea, dye: 0xf06aa8, bags: 0xb98a55, haze: 0x5f9b3c, ice: 0x6fc6f0, pills: 0xf27bb6 };
function labFallback(k, groups) {
  const base = k.from || k.ware || k.id.replace(/_p$/, ''), col = LAB_COL[k.id] ?? LAB_COL[base] ?? 0x888888;
  const add = (geo, hex, y) => { const g = toFloat(geo); g.translate(0, y, 0); const m = flatMat('fb_lab_' + hex.toString(16), hex, .6); if (!groups.has(m)) groups.set(m, []); groups.get(m).push(g); };
  if (k.t === 'd') {   // Päckchen (Inhalt in Sortenfarbe), Prime mit Goldband
    add(new THREE.BoxGeometry(k.L, k.H, k.D), 0xe8efe8, k.H / 2); add(new THREE.BoxGeometry(k.L * .8, k.H * 1.05, k.D * .75), col, k.H / 2);
    if (k.prime) add(new THREE.BoxGeometry(k.L * 1.02, k.H * .3, k.D * .25), 0xe0b040, k.H * .55);
  } else if (k.t === 'b') { add(new THREE.BoxGeometry(k.L, k.H * .4, k.D), 0x9aa0a6, k.H * .2); add(new THREE.BoxGeometry(k.L * .88, k.H * .6, k.D * .85), col, k.H * .7); }
  else if (/reag|fert/.test(k.id)) { add(new THREE.BoxGeometry(k.L, k.H * .85, k.D), col, k.H * .425); add(new THREE.CylinderGeometry(.025, .025, k.H * .15, 10), 0x222222, k.H * .925); }
  else if (k.id === 'dye' || k.id === 'cat') { add(new THREE.CylinderGeometry(k.L / 2, k.L / 2, k.H * .8, 12), col, k.H * .4); add(new THREE.CylinderGeometry(k.L * .3, k.L * .3, k.H * .2, 10), 0x222222, k.H * .9); }
  else add(new THREE.BoxGeometry(k.L, k.H, k.D), col, k.H / 2);
}
function boxFrom(bb, out) {
  const s = bb.getSize(new THREE.Vector3()), c = bb.getCenter(new THREE.Vector3());
  out.push({ c: c.toArray(), h: [Math.max(.006, s.x / 2), Math.max(.006, s.y / 2), Math.max(.006, s.z / 2)], q: [0, 0, 0, 1] });
}
// Waffen-Bauteile einzeln (für die Montage-Animation an der Werkbank): [{part, parts:[{geometry, material}], offset}]
// Lauf mit fest montierter Mündung: zusätzlich body (ohne) und dev (nur die Mündung) – die Werkbank blendet dev aus, sobald ein Mündungsaufsatz anfliegt
export function weaponParts(wid) {
  const r = roots.get('w_' + wid); if (!r) return [];
  const out = [];
  for (const c of r.children) {
    if (!c.userData?.part || isCol(c)) continue;
    const groups = collect(c, r), P = { part: c.userData.part, parts: merged(groups), body: null, dev: null };
    const dg = new Map(); c.traverse(o => { if (o !== c && isDev(o)) collect(o, r, dg); });
    if (dg.size) { P.dev = merged(dg); P.body = merged(collect(c, r, new Map(), isDev)); }
    out.push(P);
  }
  const order = ['receiver', 'barrel', 'handguard', 'stock', 'grip', 'sight', 'mag', 'extra'];
  return out.sort((a, b) => order.indexOf(a.part) - order.indexOf(b.part));
}
// Mesh-Gruppe einer Ware (für Hand, Vorschau, Montage)
export function kindMesh(K) {
  const g = new THREE.Group();
  for (const p of K.parts) { const m = new THREE.Mesh(p.geometry, p.material); m.castShadow = true; m.receiveShadow = true; g.add(m); }
  return g;
}
