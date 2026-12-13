// Lädt die in Blender gebauten Modelle (assets/*.glb, siehe blender/build_all.py) und legt sie als einfache Geometrien ab.
// LIB[name] = { v, t, g, parts: [{ name, p, spin, v, t, g }], smoke, fire, spots, top }   v = Farbe, t = vom Spiel eingefärbt (Kleidung), g = leuchtet
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
export const LIB = {};
// Farben stehen als Wurzel in 8 Bit im Netz (feinere Schatten), Normalen gibt es nicht: alle Flächen sind flach schattiert
const patch = (m, extra) => { m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <color_vertex>', '#if defined( USE_COLOR_ALPHA )\n vColor = vec4( color.rgb * color.rgb, 1.0 );\n#endif\n#ifdef USE_INSTANCING_COLOR\n vColor.xyz *= instanceColor.xyz;\n#endif').replace('#include <beginnormal_vertex>', 'vec3 objectNormal = vec3( 0.0, 1.0, 0.0 );'); extra?.(s); }; m.customProgramCacheKey = () => 'ev' + (extra ? extra.key : ''); return m; };
// Schnee liegt auf allem, was nach oben zeigt (SNOW 0–1, UP = „oben“ im Kameraraum)
export const SNOW = { value: 0 }, UP = { value: new THREE.Vector3(0, 1, 0) }, TIME = { value: 0 };
const snow = s => { s.uniforms.uSnow = SNOW; s.uniforms.uUp = UP; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uSnow; uniform vec3 uUp;').replace('#include <color_fragment>', '#include <color_fragment>\n if ( uSnow > 0.0 ) { vec3 sn = normalize( cross( dFdx( vViewPosition ), dFdy( vViewPosition ) ) ); diffuseColor.rgb = mix( diffuseColor.rgb, vec3( .88, .92, 1. ), uSnow * smoothstep( .25, .8, dot( sn, uUp ) ) * .64 ); }'); }; snow.key = 's';
const lam = (o, x = snow) => patch(new THREE.MeshLambertMaterial({ vertexColors: true, flatShading: true, ...o }), x);
const sway = s => { snow(s); s.uniforms.uT = TIME; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;').replace('#include <begin_vertex>', 'vec3 transformed = position;\n#ifdef USE_INSTANCING\n float sw = position.y * position.y * .016; transformed.x += sin( uT * 1.3 + instanceMatrix[3].x * .7 + instanceMatrix[3].z ) * sw; transformed.z += cos( uT * 1.1 + instanceMatrix[3].z * .8 ) * sw * .7;\n#endif'); }; sway.key = 'y';
export const MAT = { v: lam(), t: lam(), g: patch(new THREE.MeshBasicMaterial({ vertexColors: true })), ground: lam(), leaf: lam({}, sway) };
export const ghostMat = () => ({ v: lam({ transparent: true, opacity: .72 }), t: lam({ transparent: true, opacity: .72 }), g: patch(new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: .8 })) });
export const tint = c => ({ ...MAT, t: lam({ color: c }) });          // eine Farbe für alle t-Teile (Fahnen)
export const clipMat = plane => ({ v: lam({ clippingPlanes: [plane], side: THREE.DoubleSide }), t: lam({ clippingPlanes: [plane], side: THREE.DoubleSide }), g: patch(new THREE.MeshBasicMaterial({ vertexColors: true, clippingPlanes: [plane] })) });
const wave = s => { s.uniforms.uT = TIME; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uT;').replace('#include <begin_vertex>', 'vec3 transformed = position; transformed.y += sin( position.x * 1.9 + uT * 1.3 ) * .022 + sin( position.z * 2.3 - uT * 1.7 + position.x ) * .026;'); }; wave.key = 'w';
MAT.water = lam({ transparent: true, opacity: .88 }, wave);

const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder); const jobs = new Map(), P = new THREE.Vector3(), M = new THREE.Matrix4(), I = new THREE.Matrix4();
function bake(list, off) {                                   // mehrere Netze gleichen Materials → eine Geometrie
  let n = 0, k = 0; for (const { mesh: m } of list) { n += m.geometry.attributes.position.count; k += m.geometry.index ? m.geometry.index.count : m.geometry.attributes.position.count; }
  const pos = new Float32Array(n * 3), col = new Uint8Array(n * 4), ix = n > 65535 ? new Uint32Array(k) : new Uint16Array(k); let a = 0, b = 0;
  for (const { mesh: m, mat } of list) { const g = m.geometry, p = g.attributes.position, c = g.attributes.color, q = g.index; for (let i = 0; i < p.count; i++) { P.fromBufferAttribute(p, i).applyMatrix4(mat); pos[(a + i) * 3] = P.x - off[0]; pos[(a + i) * 3 + 1] = P.y - off[1]; pos[(a + i) * 3 + 2] = P.z - off[2]; col[(a + i) * 4] = c.getX(i) * 255 + .5; col[(a + i) * 4 + 1] = c.getY(i) * 255 + .5; col[(a + i) * 4 + 2] = c.getZ(i) * 255 + .5; col[(a + i) * 4 + 3] = 255; } const l = q ? q.count : p.count; for (let i = 0; i < l; i++) ix[b + i] = a + (q ? q.getX(i) : i); a += p.count; b += l; g.dispose(); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 4, true)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingSphere(); g.computeBoundingBox(); return g;
}
export function loadFile(f) {
  if (!jobs.has(f)) jobs.set(f, loader.loadAsync(new URL(`../assets/${f}.glb`, import.meta.url).href).then(G => {
    G.scene.updateMatrixWorld(true); for (const root of [...G.scene.children]) {
      const u = root.userData, e = { name: u.m || root.name, parts: [], smoke: JSON.parse(u.smoke || '[]'), fire: JSON.parse(u.fire || '[]'), spots: JSON.parse(u.spots || '[]') }, by = new Map(); I.copy(root.parent.matrixWorld).invert();
      root.traverse(o => { if (!o.isMesh) return; let q = o; while (q && q !== root && !q.userData.part) q = q.parent; const part = q?.userData.part ? q : null, key = part?.userData.part || ''; if (!by.has(key)) by.set(key, { node: part, mats: {} }); (by.get(key).mats[o.material.name[0]] ||= []).push({ mesh: o, mat: new THREE.Matrix4().multiplyMatrices(I, o.matrixWorld) }); });
      for (const [key, { node, mats }] of by) { const off = node ? node.userData.p : [0, 0, 0], t = key ? { name: key, p: off, spin: node.userData.spin?.some(Boolean) ? node.userData.spin : null } : e; for (const m in mats) t[m] = bake(mats[m], off); if (key) e.parts.push(t); }
      e.parts.sort((a, b) => a.name < b.name ? -1 : 1); e.top = Math.max(.1, ...[e.v, e.t, e.g].filter(Boolean).map(g => g.boundingBox.max.y)); LIB[e.name] = e;
    }
  }).catch(e => { jobs.delete(f); throw e; })); return jobs.get(f);
}
// Viele gleiche Körper in einem Zeichenaufruf; jedes Bild: begin(), put(…), end()
export class Inst {
  constructor(scene, geo, mat, cap, o = {}) { const m = this.m = new THREE.InstancedMesh(geo, mat, cap); m.frustumCulled = false; m.castShadow = o.cast ?? true; m.receiveShadow = o.recv ?? true; m.count = 0; if (o.color) { m.setColorAt(0, new THREE.Color(1, 1, 1)); } this.cap = cap; this.n = 0; this.color = !!o.color; if (o.order) m.renderOrder = o.order; scene.add(m); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); }
  begin() { this.n = 0; } put(mat, c) { if (this.n >= this.cap) return; this.m.setMatrixAt(this.n, mat); if (this.color && c) this.m.setColorAt(this.n, c); this.n++; }
  end() { const m = this.m; m.count = this.n; m.visible = this.n > 0; if (!this.n) return; m.instanceMatrix.needsUpdate = true; if (this.color) m.instanceColor.needsUpdate = true; } drop() { this.m.removeFromParent(); this.m.dispose(); }
}
const E = new THREE.Euler(), N = new THREE.Matrix4(), T = new THREE.Matrix4();
// Figur aus Körper und beweglichen Teilen (Tiere, Angreifer). pose(name, nr, euler) stellt die Gelenke.
export class Rig {
  constructor(scene, name, cap, o = {}) { const e = LIB[name]; this.sets = []; const add = (src, p, key, i) => { for (const m of ['v', 't', 'g']) if (src[m]) { const f = this.sets.find(s => s.key === key && s.mat === m && key); const inst = f ? f.inst : new Inst(scene, src[m], MAT[m], cap * (key === 'leg' ? 4 : 1), { color: m === 't' || o.color, cast: o.cast }); this.sets.push({ inst, p, key, i, mat: m, name: src.name || '' }); } }; add(e, [0, 0, 0], '', 0); for (const q of e.parts) { const k = q.name.replace(/\d+$/, ''); add(q, q.p, k, +(q.name.match(/\d+$/)?.[0] ?? 0)); } this.e = e; }
  begin() { for (const s of this.sets) s.inst.begin(); } end() { for (const s of this.sets) s.inst.end(); } drop() { for (const s of this.sets) s.inst.drop(); }
  put(mat, pose, c) { for (const s of this.sets) { if (!s.key) { s.inst.put(mat, c); continue; } E.set(0, 0, 0); pose?.(s.key, s.i, E); N.makeRotationFromEuler(E).setPosition(s.p[0], s.p[1], s.p[2]); T.multiplyMatrices(mat, N); s.inst.put(T, c); } }
}
// Ein Gebäude o. Ä. als Gruppe; bewegliche Teile in userData.spin
export function model(name, mats = MAT, shadow = true) {
  const e = LIB[name]; if (!e) return null; const g = new THREE.Group(), mk = (s, to) => { for (const m of ['v', 't', 'g']) if (s[m] && mats[m]) { const q = new THREE.Mesh(s[m], mats[m]); q.castShadow = shadow && m !== 'g'; q.receiveShadow = shadow; to.add(q); } }; mk(e, g);
  g.userData.parts = []; for (const p of e.parts) { const q = new THREE.Group(); q.position.set(...p.p); mk(p, q); g.add(q); g.userData.parts.push({ o: q, name: p.name, spin: p.spin, p: p.p }); } g.userData.e = e; return g;
}
