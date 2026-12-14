// Lädt die Blender-Modelle (assets/*.glb) und stellt Materialien, Instanzen und Figuren bereit. Nebel des Krieges steckt in jedem Material.
// LIB[name] = { v, t, g, parts: [{ name, p, v, t, g }], smoke, fire, top }   v = Farbe, t = Spielerfarbe, g = leuchtet
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
export const LIB = {};
const dummy = new THREE.DataTexture(new Uint8Array([255]), 1, 1, THREE.RedFormat); dummy.needsUpdate = true;
export const TIME = { value: 0 }, SNOW = { value: 0 }, UP = { value: new THREE.Vector3(0, 1, 0) }, FOG = { value: dummy }, FOGS = { value: 0 }, DARK = { value: new THREE.Color(0x1b2433) };
// fog: 0 unbekannt (Nebelbank), ~0,5 erkundet (blass), 1 im Blick
const FOGV = 'varying vec2 vWp; uniform sampler2D uFog; uniform float uFogS, uT; uniform vec3 uDark;\n';
function patch(m, o = {}) {
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uT: TIME, uFog: FOG, uFogS: FOGS, uDark: DARK, uSnow: SNOW, uUp: UP });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vWp; uniform float uT;' + (o.ring ? '' : '')).replace('#include <color_vertex>', '#if defined( USE_COLOR_ALPHA )\n vColor = vec4( color.rgb * color.rgb, 1.0 );\n#elif defined( USE_COLOR )\n vColor = color;\n#elif defined( USE_INSTANCING_COLOR )\n vColor = vec3( 1.0 );\n#endif\n#ifdef USE_INSTANCING_COLOR\n vColor.xyz *= instanceColor.xyz;\n#endif').replace('#include <beginnormal_vertex>', o.normal ? '#include <beginnormal_vertex>' : 'vec3 objectNormal = vec3( 0.0, 1.0, 0.0 );')
      .replace('#include <begin_vertex>', ({ sway: 'vec3 transformed = position;\n#ifdef USE_INSTANCING\n float sw = position.y * position.y * .016; transformed.x += sin( uT * 1.3 + instanceMatrix[3].x * .7 + instanceMatrix[3].z ) * sw; transformed.z += cos( uT * 1.1 + instanceMatrix[3].z * .8 ) * sw * .7;\n#endif', wave: 'vec3 transformed = position; transformed.y += sin( position.x * 1.9 + uT * 1.3 ) * .022 + sin( position.z * 2.3 - uT * 1.7 + position.x ) * .026;' }[o.move] || '#include <begin_vertex>') + '\n{ vec4 wq = vec4( transformed, 1.0 );\n#ifdef USE_INSTANCING\n wq = instanceMatrix * wq;\n#endif\n vWp = ( modelMatrix * wq ).xz; }');
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uSnow; uniform vec3 uUp;\n' + FOGV);
    if (o.snow !== false) f = f.replace('#include <color_fragment>', '#include <color_fragment>\n if ( uSnow > 0.0 ) { vec3 sn = normalize( cross( dFdx( vViewPosition ), dFdy( vViewPosition ) ) ); diffuseColor.rgb = mix( diffuseColor.rgb, vec3( .88, .92, 1. ), uSnow * smoothstep( .25, .8, dot( sn, uUp ) ) * .64 ); }');
    f = f.replace('#include <opaque_fragment>', `#include <opaque_fragment>\n { float fv = texture2D( uFog, vWp * uFogS ).r; ${o.live ? 'gl_FragColor.a *= smoothstep( .6, .9, fv );' : `float w = sin( vWp.x * .21 + uT * .13 ) * sin( vWp.y * .17 - uT * .1 ) * .5 + sin( vWp.x * .07 - vWp.y * .09 + uT * .07 ) * .5; vec3 c = gl_FragColor.rgb; float g = dot( c, vec3( .3, .59, .11 ) ); c = mix( mix( c, vec3( g ) * vec3( .86, .95, 1.12 ), .5 ) * .5, c, smoothstep( .5, 1., fv ) ); gl_FragColor.rgb = mix( uDark * ( 1. + w * .16 ), c, smoothstep( .04, .46, fv ) );`} }`); s.fragmentShader = f; };
  m.customProgramCacheKey = () => 'bm' + JSON.stringify(o); return m;
}
const lam = (o = {}, x) => patch(new THREE.MeshLambertMaterial({ vertexColors: true, flatShading: true, ...o }), x), bas = (o = {}, x) => patch(new THREE.MeshBasicMaterial({ vertexColors: true, ...o }), { snow: false, ...x });
export const MAT = { v: lam(), t: lam(), g: bas(), ground: lam(), leaf: lam({}, { move: 'sway' }), water: lam({ transparent: true, opacity: .86 }, { move: 'wave', snow: false }) };
export const plain = (o, x) => bas({ vertexColors: false, ...o }, x), solid = (o, x) => lam({ vertexColors: false, ...o }, x);
export const tint = c => ({ ...MAT, t: lam({ color: c }) });
export const ghost = c => ({ v: lam({ transparent: true, opacity: .62, color: c }), t: lam({ transparent: true, opacity: .62, color: c }), g: bas({ transparent: true, opacity: .7, color: c }) });
export const cut = (plane, c) => ({ v: lam({ clippingPlanes: [plane], side: THREE.DoubleSide }), t: lam({ clippingPlanes: [plane], side: THREE.DoubleSide, color: c }), g: bas({ clippingPlanes: [plane] }) });

const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder); const jobs = new Map(), P = new THREE.Vector3(), I = new THREE.Matrix4();
function bake(list, off) {                                   // mehrere Netze gleichen Materials → eine Geometrie
  let n = 0, k = 0; for (const { mesh: m } of list) { n += m.geometry.attributes.position.count; k += m.geometry.index ? m.geometry.index.count : m.geometry.attributes.position.count; }
  const pos = new Float32Array(n * 3), col = new Uint8Array(n * 4), ix = n > 65535 ? new Uint32Array(k) : new Uint16Array(k); let a = 0, b = 0;
  for (const { mesh: m, mat } of list) { const g = m.geometry, p = g.attributes.position, c = g.attributes.color, q = g.index; for (let i = 0; i < p.count; i++) { P.fromBufferAttribute(p, i).applyMatrix4(mat); pos[(a + i) * 3] = P.x - off[0]; pos[(a + i) * 3 + 1] = P.y - off[1]; pos[(a + i) * 3 + 2] = P.z - off[2]; col[(a + i) * 4] = c.getX(i) * 255 + .5; col[(a + i) * 4 + 1] = c.getY(i) * 255 + .5; col[(a + i) * 4 + 2] = c.getZ(i) * 255 + .5; col[(a + i) * 4 + 3] = 255; } const l = q ? q.count : p.count; for (let i = 0; i < l; i++) ix[b + i] = a + (q ? q.getX(i) : i); a += p.count; b += l; g.dispose(); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.BufferAttribute(col, 4, true)); g.setIndex(new THREE.BufferAttribute(ix, 1)); g.computeBoundingSphere(); g.computeBoundingBox(); return g;
}
export function loadFile(f) {
  if (!jobs.has(f)) jobs.set(f, loader.loadAsync(new URL(`../assets/${f}.glb`, import.meta.url).href).then(G => {
    G.scene.updateMatrixWorld(true); for (const root of [...G.scene.children]) {
      const u = root.userData, e = { name: u.m || root.name, parts: [], smoke: JSON.parse(u.smoke || '[]'), fire: JSON.parse(u.fire || '[]') }, by = new Map(); I.copy(root.parent.matrixWorld).invert();
      root.traverse(o => { if (!o.isMesh) return; let q = o; while (q && q !== root && !q.userData.part) q = q.parent; const part = q?.userData.part ? q : null, key = part?.userData.part || ''; if (!by.has(key)) by.set(key, { node: part, mats: {} }); (by.get(key).mats[o.material.name[0]] ||= []).push({ mesh: o, mat: new THREE.Matrix4().multiplyMatrices(I, o.matrixWorld) }); });
      for (const [key, { node, mats }] of by) { const off = node ? node.userData.p : [0, 0, 0], t = key ? { name: key, p: off, spin: node.userData.spin?.some(Boolean) ? node.userData.spin : null } : e; for (const m in mats) t[m] = bake(mats[m], off); if (key) e.parts.push(t); }
      e.parts.sort((a, b) => a.name < b.name ? -1 : 1); e.top = Math.max(.1, ...[e.v, e.t, e.g].filter(Boolean).map(g => g.boundingBox.max.y)); LIB[e.name] = e;
    }
  }).catch(e => { jobs.delete(f); throw e; })); return jobs.get(f);
}
// Viele gleiche Körper in einem Zeichenaufruf; jedes Bild: begin(), put(…), end(). Wächst bei Bedarf mit
export class Inst {
  constructor(scene, geo, mat, cap, o = {}) { this.s = scene; this.geo = geo; this.mat = mat; this.o = o; this.color = !!o.color; this.n = 0; this._make(cap); }
  _make(cap) { const old = this.m, m = this.m = new THREE.InstancedMesh(this.geo, this.mat, cap); m.frustumCulled = false; m.castShadow = this.o.cast ?? true; m.receiveShadow = this.o.recv ?? true; m.count = 0; if (this.color) m.setColorAt(0, new THREE.Color(1, 1, 1)); if (this.o.order) m.renderOrder = this.o.order; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (old) { m.instanceMatrix.array.set(old.instanceMatrix.array); if (this.color) m.instanceColor.array.set(old.instanceColor.array); old.removeFromParent(); old.dispose(); } this.cap = cap; this.s.add(m); }
  begin() { this.n = 0; } put(mat, c) { if (this.n >= this.cap) { if (this.cap >= 6000) return; this._make(this.cap * 2); } this.m.setMatrixAt(this.n, mat); if (this.color && c) this.m.setColorAt(this.n, c); this.n++; }
  end() { const m = this.m; m.count = this.n; m.visible = this.n > 0; if (!this.n) return; m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, this.n * 16); m.instanceMatrix.needsUpdate = true; if (this.color) { m.instanceColor.clearUpdateRanges(); m.instanceColor.addUpdateRange(0, this.n * 3); m.instanceColor.needsUpdate = true; } } drop() { this.m.removeFromParent(); this.m.dispose(); }
}
const E = new THREE.Euler(), N = new THREE.Matrix4(), T = new THREE.Matrix4(), MV = [0, 0, 0];
// Figur aus Körper und beweglichen Teilen. pose(name, nr, euler, versatz) stellt die Gelenke
export class Rig {
  constructor(scene, name, cap = 24) { const e = this.e = LIB[name]; this.sets = []; const add = (src, p, key, i) => { for (const m of ['v', 't', 'g']) if (src[m]) this.sets.push({ inst: new Inst(scene, src[m], MAT[m], cap, { color: m === 't' }), p, key, i, name: src.name || '', spin: src.spin }); }; add(e, [0, 0, 0], '', 0); for (const q of e.parts) add(q, q.p, q.name.replace(/\d+$/, ''), +(q.name.match(/\d+$/)?.[0] ?? 0)); }
  begin() { for (const s of this.sets) s.inst.begin(); } end() { for (const s of this.sets) s.inst.end(); } drop() { for (const s of this.sets) s.inst.drop(); }
  put(mat, c, pose) { for (const s of this.sets) { if (!s.key) { s.inst.put(mat, c); continue; } E.set(0, 0, 0); MV[0] = MV[1] = MV[2] = 0; if (s.spin) E.set(s.spin[0] * TIME.value, s.spin[1] * TIME.value, s.spin[2] * TIME.value); pose?.(s.key, s.i, E, MV); N.makeRotationFromEuler(E).setPosition(s.p[0] + MV[0], s.p[1] + MV[1], s.p[2] + MV[2]); T.multiplyMatrices(mat, N); s.inst.put(T, c); } }
}
// Einzelnes Modell als Gruppe (Bauvorschau, Baustelle, einstürzendes Gebäude, Symbolbilder)
export function model(name, mats = MAT, shadow = true) { const e = LIB[name]; if (!e) return null; const g = new THREE.Group(), mk = (s, to) => { for (const m of ['v', 't', 'g']) if (s[m] && mats[m]) { const q = new THREE.Mesh(s[m], mats[m]); q.castShadow = shadow && m !== 'g'; q.receiveShadow = shadow; to.add(q); } }; mk(e, g); for (const p of e.parts) { const q = new THREE.Group(); q.position.set(...p.p); q.name = p.name; mk(p, q); g.add(q); } g.userData.e = e; return g; }
