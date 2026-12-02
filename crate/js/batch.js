// Ruhende Teile bündeln (Leon 02.12.2026: „wenn alles freigeschaltet ist, laggt das Spiel“).
// Mit allen Ausbauten stehen ~2200 Einzel-Meshes in der Szene (Regale, Werkbänke, Maschinen, Laden, Labor …); jedes kostet je Durchlauf
// (Schatten + Bild) einen Zeichenaufruf samt Matrix-/Licht-Uniforms – das war der Engpass (CPU-Profil: ~40 % Uniform-Uploads).
// Hier: Meshes, die sich einige Sekunden nicht verändert haben, werden je Material + Schattenflags + 12-m-Zelle zu einem Mesh
// (Weltkoordinaten) zusammengefasst; die Originale wandern auf Ebene 1 (Kamera, Schatten- und Würfelkameras sehen nur Ebene 0).
// Ändert sich ein Original danach (Lage, Sichtbarkeit, Material, Geometrie, Schattenflag, aus der Szene genommen), fliegt es sofort
// und für immer aus dem Bündel (zurück auf Ebene 0) und das Bündel wird neu gebaut (höchstens eins je Bild). Module merken nichts:
// visible/position/material der Originale gehören weiter ihnen.
// Ausgenommen: InstancedMesh (Ware), Skinned (Figuren), durchsichtige/mehrfache Materialien, eigene onBeforeRender, ohne Frustum-Culling,
// Morph-Ziele, alles an der Kamera (Hände, getragene Kiste), Wind-Materialien (outdoor.js), userData.noBatch (auch an Eltern).
// Modul (app.use): name · frame (nach dem Bild davor: matrixWorld ist aktuell) · clear() · stats()
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const CELL = 12, STABLE = 3, SCAN = 1, HIDE = 1, BUDGET = 2.5;   // … , Bauzeit je Bild (ms)   // Zellgröße (m), so viele Prüfungen unverändert, Prüfabstand (s), Ebene der Originale
const _proto = THREE.Object3D.prototype.onBeforeRender;
// Kopie mit Float32-Attributen: die Modelle sind quantisiert (Meshopt/KHR_mesh_quantization: Int16 normalisiert, Maßstab im Knoten) –
// direkt in Weltkoordinaten umgerechnet würden die Werte auf −1…1 abgeschnitten (Teile fielen in sich zusammen).
// mirror: gespiegelte Lage (Determinante < 0) → Dreiecksumlauf umdrehen, sonst zeigt die Rückseite nach außen
function flat(src, mirror) {
  const g = new THREE.BufferGeometry(), n0 = src.attributes.position.count;
  let idx = src.index ? Uint32Array.from(src.index.array) : null;
  if (mirror) { if (!idx) { idx = new Uint32Array(n0); for (let i = 0; i < n0; i++) idx[i] = i; } for (let i = 0; i + 2 < idx.length; i += 3) { const t = idx[i + 1]; idx[i + 1] = idx[i + 2]; idx[i + 2] = t; } }
  for (const [k, a] of Object.entries(src.attributes)) {
    const n = a.count, s = a.itemSize, out = new Float32Array(n * s);
    for (let i = 0; i < n; i++) { out[i * s] = a.getX(i); if (s > 1) out[i * s + 1] = a.getY(i); if (s > 2) out[i * s + 2] = a.getZ(i); if (s > 3) out[i * s + 3] = a.getW(i); }
    g.setAttribute(k, new THREE.BufferAttribute(out, s));
  }
  if (idx) g.setIndex(new THREE.BufferAttribute(idx, 1));
  return g;
}

export class Batch {
  constructor() { this.name = 'batch'; this.cand = new Map(); this.src = new Map(); this.groups = new Map(); this.dirty = new Set(); this.urgent = new Set(); this.t = 0; this.on = true; }
  init(app) {
    this.app = app; app.batch = this;
    this.root = new THREE.Group(); this.root.name = 'batches'; this.root.userData.noBatch = true; app.scene.add(this.root);
  }
  // ---------- Eignung ----------
  _ok(o) {
    if (!o.isMesh || o.isInstancedMesh || o.isSkinnedMesh || o.isBatchedMesh || o.userData.noBatch || o.userData.batchOut) return false;
    const m = o.material; if (!m || Array.isArray(m) || m.transparent || m.userData?.wind || m.userData?.noBatch || !o.frustumCulled || o.onBeforeRender !== _proto) return false;
    const g = o.geometry; if (!g?.attributes?.position || Object.keys(g.morphAttributes || {}).length || g.groups?.length > 1) return false;
    if (o.layers.mask !== 1) return false;
    for (let x = o.parent; x; x = x.parent) { if (x === this.app.camera || x.userData?.noBatch) return false; if (x === this.app.scene) return true; }
    return false;   // nicht (mehr) in der Szene
  }
  _shown(o) { for (let x = o; x; x = x.parent) { if (!x.visible) return false; if (x === this.app.scene) return true; } return false; }
  _sig(o) {   // was sich nicht ändern darf
    const g = o.geometry; let v = 0; for (const k in g.attributes) v += g.attributes[k].version; if (g.index) v += g.index.version;
    return o.material.id + '|' + g.id + '|' + v + '|' + (o.castShadow ? 1 : 0) + (o.receiveShadow ? 1 : 0) + '|' + o.renderOrder;
  }
  _key(o) {
    const g = o.geometry, e = o.matrixWorld.elements, at = Object.keys(g.attributes).sort().map(k => k + g.attributes[k].itemSize).join(',');   // alles wird Float32 (flat)
    return [o.material.id, at, g.index || o.matrixWorld.determinant() < 0 ? 'i' : 'n', o.castShadow ? 1 : 0, o.receiveShadow ? 1 : 0, o.renderOrder, Math.floor(e[12] / CELL), Math.floor(e[14] / CELL)].join('|');
  }
  // ---------- je Bild ----------
  frame(dt) {
    if (!this.on) return;
    // 1) gebündelte Originale prüfen (billig: Matrix, Sichtbarkeit, Signatur)
    // Lage/Sichtbarkeit jedes Bild (billig), Material/Geometrie/Schattenflag reihum (je Bild ein Zehntel)
    const part = this.part = ((this.part || 0) + 1) % 10; let i = 0;
    for (const [o, s] of this.src) if (!this._still(o, s, i++ % 10 === part)) this._eject(o, s);
    for (const k of this.urgent) this._build(k); this.urgent.clear();   // ausgeworfene sofort (sonst Geisterbild an der alten Stelle)
    // 2) gelegentlich neue Kandidaten suchen
    if ((this.t -= dt) <= 0) { this.t = SCAN; this._scan(); }
    // 3) Bündel bauen, solange das Zeitbudget reicht
    const t0 = performance.now(); for (const k of this.dirty) { this.dirty.delete(k); this._build(k); if (performance.now() - t0 > BUDGET) break; }
    // Durchgang fertig → Shader für die neuen Bündel (und inzwischen nachgeladene Modelle) im Hintergrund vorübersetzen
    if (this.built && !this.dirty.size) { this.built = false; clearTimeout(this.warmT); this.warmT = setTimeout(() => this.app.lightPool?.warm(), 400); }
  }
  _still(o, s, full) {
    if (!o.parent || !this._shown(o) || (full || o.material !== s.mat) && this._sig(o) !== s.sig) return false;
    const e = o.matrixWorld.elements, m = s.m; for (let i = 0; i < 16; i++) if (e[i] !== m[i]) return false;
    return true;
  }
  _eject(o, s) {
    this.src.delete(o); o.layers.set(0); o.userData.batchOut = true;   // bewegt/geändert → bleibt ab jetzt einzeln
    const G = this.groups.get(s.key); if (G) { G.srcs.delete(o); this.urgent.add(s.key); this.dirty.delete(s.key); }
  }
  _scan() {
    const seen = new Set();
    this.app.scene.traverse(o => {
      if (this.src.has(o) || !this._ok(o)) return;
      seen.add(o);
      const c = this.cand.get(o), sig = this._sig(o), shown = this._shown(o);
      if (!c || c.sig !== sig || !shown || !c.m.every((v, i) => v === o.matrixWorld.elements[i])) { this.cand.set(o, { sig, m: Float64Array.from(o.matrixWorld.elements), n: shown ? 1 : 0 }); return; }
      if (++c.n < STABLE) return;
      // ruhig genug → ins Bündel
      this.cand.delete(o);
      const key = this._key(o); let G = this.groups.get(key);
      if (!G) { G = { key, srcs: new Set(), mesh: null }; this.groups.set(key, G); }
      G.srcs.add(o); this.src.set(o, { key, sig, mat: o.material, m: Float64Array.from(o.matrixWorld.elements) }); this.dirty.add(key);   // versteckt erst, wenn das Bündel steht (_build)
    });
    for (const o of this.cand.keys()) if (!seen.has(o)) this.cand.delete(o);
  }
  _build(key) {
    const G = this.groups.get(key); if (!G) return;
    if (G.mesh) { this.root.remove(G.mesh); G.mesh.geometry.dispose(); G.mesh = null; }
    if (!G.srcs.size) { this.groups.delete(key); return; }
    const list = []; let mat = null, cs = false, rs = false, ro = 0;
    for (const o of G.srcs) {
      const g = flat(o.geometry, o.matrixWorld.determinant() < 0);
      g.applyMatrix4(o.matrixWorld); list.push(g); mat = o.material; cs = o.castShadow; rs = o.receiveShadow; ro = o.renderOrder;
    }
    let geo = null; try { geo = list.length === 1 ? list[0] : mergeGeometries(list, false); } catch (e) { geo = null; }
    if (list.length > 1) for (const g of list) g.dispose();
    if (!geo) { for (const o of G.srcs) { this.src.delete(o); o.layers.set(0); o.userData.batchOut = true; } this.groups.delete(key); return; }   // passt nicht zusammen → einzeln lassen
    geo.computeBoundingSphere(); geo.computeBoundingBox();
    const M = G.mesh = new THREE.Mesh(geo, mat); M.castShadow = cs; M.receiveShadow = rs; M.renderOrder = ro; M.matrixAutoUpdate = false; M.name = 'batch'; M.userData.noBatch = true;
    this.root.add(M);
    this.built = true;
    for (const o of G.srcs) o.layers.set(HIDE);   // jetzt erst die Originale ausblenden
  }
  clear() {   // neues Spiel / Laden: alles zurück, Bündel weg (die Welt wird neu aufgebaut)
    for (const [o] of this.src) o.layers.set(0);
    for (const G of this.groups.values()) if (G.mesh) { this.root.remove(G.mesh); G.mesh.geometry.dispose(); }
    this.src.clear(); this.groups.clear(); this.cand.clear(); this.dirty.clear(); this.urgent.clear();
  }
  stats() { let n = 0; for (const G of this.groups.values()) if (G.mesh) n++; return { batched: this.src.size, batches: n, pending: this.dirty.size }; }
}
