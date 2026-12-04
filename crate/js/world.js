// Szene: Licht, Himmel, Halle (hall.glb) und Einrichtung (props.glb) an den spot_*-Marken – je nach Ausbau.
// Jedes aufgestellte Möbel ist eine „Station“ {type, idx, obj, marks, cols}. Die Logik der Stationen steckt in stations.js.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import * as A from './assets.js';

// Ersatz-Aufteilung, falls hall.glb fehlt (three.js-Achsen: x Ost, z Süd, y oben; ry = Drehung der Bedienseite)
const FALLBACK = {
  spot_spawn: [-2, 0, 6, Math.PI],
  spot_rack_1: [-9, 0, -9.6, 0], spot_rack_2: [-5.6, 0, -9.6, 0], spot_rack_3: [-2.2, 0, -9.6, 0], spot_rack_4: [1.2, 0, -9.6, 0], spot_rack_5: [4.6, 0, -9.6, 0], spot_rack_6: [8, 0, -9.6, 0],
  spot_bench_1: [-4, 0, -1, 0], spot_bench_2: [0, 0, -1, 0],
  spot_pack_1: [9, 0, -4, -Math.PI / 2], spot_pack_2: [9, 0, 0, -Math.PI / 2], spot_pack_3: [9, 0, 4, -Math.PI / 2],
  spot_bay_1: [22, 0, -5, 0], spot_bay_2: [22, 0, 0, 0], spot_bay_3: [22, 0, 5, 0],
  spot_shutter_1: [16, 3.6, -5, -Math.PI / 2], spot_shutter_2: [16, 3.6, 0, -Math.PI / 2], spot_shutter_3: [16, 3.6, 5, -Math.PI / 2],
  spot_desk: [-12, 0, 8.5, Math.PI], spot_safe: [-14.5, 0, 6, Math.PI / 2], spot_chute: [-13, 0, -2, Math.PI / 2], spot_pad: [-13, 0, -2, 0],
  spot_pegwall_1: [-15.6, 0, 2.5, Math.PI / 2], spot_pegwall_2: [-6, 0, 10.6, Math.PI], spot_range: [2, 0, 7.5, Math.PI / 2], spot_neon: [0, 5.2, -10.8, 0],
};

export const SLOT_LIGHT = { i: 4, d: 2.1 };   // Fachlicht: Stärke, Reichweite (m)
export class World {
  constructor(renderer, scene, phys) {
    this.renderer = renderer; this.scene = scene; this.phys = phys;
    this.spots = {}; this.stations = []; this.lights = []; this.cache = new Map(); this.byType = {};
  }
  build() {
    this._env(); this._sky(); this._hall(); this._lights();
  }
  _env() {
    const pm = new THREE.PMREMGenerator(this.renderer);
    this.scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture;
    this.scene.environmentIntensity = .35;
    this.scene.background = new THREE.Color('#9fc4e8');
    this.scene.fog = new THREE.Fog('#b9d3ea', 70, 220);
  }
  _sky() {
    const g = new THREE.SphereGeometry(400, 32, 16);
    const m = new THREE.ShaderMaterial({
      side: THREE.BackSide, depthWrite: false, fog: false,
      uniforms: { top: { value: new THREE.Color('#5d9be0') }, mid: { value: new THREE.Color('#a8cdef') }, bot: { value: new THREE.Color('#dfe9ee') } },
      vertexShader: 'varying vec3 vp; void main(){ vp = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }',
      fragmentShader: `uniform vec3 top, mid, bot; varying vec3 vp;
        float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
        float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
        void main(){ float y = vp.y; vec3 c = y > .0 ? mix(mid, top, smoothstep(.0,.6,y)) : mix(mid, bot, smoothstep(.0,-.2,y));
          vec2 uv = vp.xz / max(.08, vp.y) * 1.6; float cl = n(uv) * .6 + n(uv * 2.3) * .3 + n(uv * 5.1) * .1;
          cl = smoothstep(.55, .8, cl) * smoothstep(.02, .25, y); c = mix(c, vec3(1.), cl * .85);
          gl_FragColor = vec4(c, 1.); }`,
    });
    this.sky = new THREE.Mesh(g, m); this.sky.renderOrder = -1; this.scene.add(this.sky);
  }
  _hall() {
    const r = A.tpl('hall');
    if (r) {
      // Teil annex_wall (Wand zu Halle 2) getrennt: eigene Gruppe + eigene col, zones.js öffnet sie nach dem Kauf
      // Teile mit Prop hide_if (z. B. fence_shop): eigene Gruppe + col, verschwinden mit dem Ausbau (syncOptional)
      const pn = A.partNodes('hall'), an = pn.annex_wall, hid = Object.values(pn).filter(n => n.userData?.hide_if),
        doors = Object.entries(pn).filter(([k]) => /^door_/.test(k)).map(([, n]) => n),   // door_yard (Hoftür), door_lot (Grundstück Süd): setzt halldoor.js ein
        inA = (an || doors.length || hid.length) ? (p => p === an || doors.includes(p) || hid.includes(p)) : null;
      const grp = A.staticGroup('hall', inA); this.scene.add(grp); this.hall = grp;
      this.phys.addStatic(A.colBoxes(r, r, inA), grp, { type: 'wall' });
      if (an) {
        const g = A.nodeGroup(an), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(an.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); this.scene.add(g); g.updateMatrixWorld(true);
        const bb = new THREE.Box3().setFromObject(g), sz = bb.getSize(new THREE.Vector3());
        this.annex = { obj: g, rest: g.position.clone(), height: sz.y, width: Math.max(sz.x, sz.z), center: bb.getCenter(new THREE.Vector3()).sub(g.position) };
        this.annex.cols = this.phys.addStatic(A.colBoxes(an, an), g, { type: 'annex', obj: g });
      }
      this.optional = hid.map(n => {
        const g = A.nodeGroup(n), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(n.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); this.scene.add(g); g.updateMatrixWorld(true);
        return { part: n.userData.part, hideIf: n.userData.hide_if, obj: g, cols: this.phys.addStatic(A.colBoxes(n, n), g, { type: 'wall' }) };
      });
      const mk = A.marks(r);
      for (const [n, m] of Object.entries(mk)) this.spots[n] = { p: m.p.clone(), q: m.q.clone(), ud: m.ud };
    } else {
      // Ersatzhalle: Boden, Wände mit Toröffnungen
      const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 60), A.flatMat('fb_floor', 0xcfcdc8, .45)); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; this.scene.add(floor);
      const wall = A.flatMat('fb_wall', 0x7b3b2a, .9), boxes = [];
      const W = (x, z, w, d, h = 7) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wall); m.position.set(x, h / 2, z); m.castShadow = m.receiveShadow = true; this.scene.add(m); boxes.push({ c: [x, h / 2, z], h: [w / 2, h / 2, d / 2], q: [0, 0, 0, 1] }); };
      W(0, -11, 32, .4); W(0, 11, 32, .4); W(-16, 0, .4, 22);
      W(16, -9.4, .4, 3.2); W(16, -2.5, .4, 1.4); W(16, 2.5, .4, 1.4); W(16, 9.4, .4, 3.2);
      for (const z of [-5, 0, 5]) W(16, 5.3, .4, 3.6, 3.4);
      this.phys.addStatic(boxes, new THREE.Object3D(), { type: 'wall' });
    }
    for (const [n, v] of Object.entries(FALLBACK)) if (!this.spots[n]) this.spots[n] = { p: new THREE.Vector3(v[0], v[1], v[2]), q: new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), v[3]), ud: {} };
  }
  _lights() {
    const hemi = new THREE.HemisphereLight('#dbe8ff', '#8a6a52', .8); this.scene.add(hemi);
    const sun = new THREE.DirectionalLight('#fff0d8', 2.6); sun.position.set(28, 34, 16); sun.target.position.set(0, 0, 0);
    sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); const c = sun.shadow.camera; c.left = -34; c.right = 34; c.top = 26; c.bottom = -26; c.near = 1; c.far = 110;
    sun.shadow.bias = -.0004; sun.shadow.normalBias = .03; sun.shadow.radius = 3;
    this.scene.add(sun, sun.target); this.sun = sun;
    // Hallenleuchten aus den light_*-Marken (höchstens 10 echte Lichter, Rest nur leuchtend)
    let n = 0;
    for (const [name, s] of Object.entries(this.spots)) {
      if (!name.startsWith('light_') || n >= 10) continue;
      const col = s.ud?.color || '#ffe2b0', pw = +(s.ud?.power || 1);
      const L = new THREE.PointLight(col, 9 * Math.min(3, pw), 16, 1.6); L.position.copy(s.p); this.scene.add(L); this.lights.push(L); n++;
    }
    if (!n) for (const [x, z] of [[-8, -4], [0, -4], [8, -4], [-8, 5], [0, 5], [8, 5]]) { const L = new THREE.PointLight('#ffe2b0', 14, 16, 1.6); L.position.set(x, 6, z); this.scene.add(L); this.lights.push(L); }
  }
  // Teile mit hide_if nach Ausbaustand zeigen/verstecken (samt Kollision)
  syncOptional(eco) { for (const o of this.optional || []) { const on = !eco?.has(o.hideIf); o.obj.visible = on; for (const c of o.cols) c.setEnabled(on); } }
  // ---------- Möbel aufstellen ----------
  _meshOf(name) {
    if (!this.cache.has(name)) this.cache.set(name, A.bodyGroup(name));
    const src = this.cache.get(name); if (!src) return null;
    const g = new THREE.Group(); for (const m of src.children) { const c = new THREE.Mesh(m.geometry, m.material); c.castShadow = m.castShadow; c.receiveShadow = true; g.add(c); }
    return g;
  }
  // Stellt p_<name> an spot auf; gibt Station zurück (gleicher Spot → vorhandene Station)
  place(type, name, spotName, idx = 0) {
    const have = this.stations.find(s => s.spot === spotName); if (have) return have;
    const sp = this.spots[spotName]; if (!sp) { console.warn('[world] Spot fehlt', spotName); return null; }
    const obj = this._meshOf(name) || this._fallbackProp(name);
    obj.position.copy(sp.p); obj.quaternion.copy(sp.q); obj.updateMatrixWorld(true); this.scene.add(obj);
    const r = A.tpl(name);
    const st = { type, name, idx, spot: spotName, obj, marks: r ? A.marks(r) : {}, parts: {} };
    if (r) {
      for (const [pn, node] of Object.entries(A.partNodes(name))) {
        const g = A.nodeGroup(node), m = new THREE.Matrix4().copy(r.matrixWorld).invert().multiply(node.matrixWorld);
        m.decompose(g.position, g.quaternion, g.scale); obj.add(g); st.parts[pn] = g; g.userData.rest = g.quaternion.clone(); g.userData.restP = g.position.clone();
      }
    }
    // Fachlicht (Regale, Leon 02.12.2026): je light_slot_*-Marke ein kleines warmes Punktlicht unter der LED-Leiste.
    // Viele davon kosten nichts extra: lightpool.js zeigt je Bild nur die nächsten N Lichter (feste Zahl → keine Shader-Neuübersetzung).
    for (const [mn, m] of Object.entries(st.marks)) {
      if (!mn.startsWith('light_slot_')) continue;
      const L = new THREE.PointLight(m.ud?.color || '#ffe3bd', SLOT_LIGHT.i * (+(m.ud?.power) || 1), SLOT_LIGHT.d, 2); L.position.copy(m.p); L.userData.poolBoost = -.6; L.userData.slotLight = 1; L.userData.mark = mn; obj.add(L); (st.lights ||= []).push(L);
    }
    const boxes = r ? A.colBoxes(r) : this._fallbackBoxes(name);
    st.cols = this.phys.addStatic(boxes.filter(b => b), obj, st);
    this.stations.push(st); (this.byType[type] ||= []).push(st);
    return st;
  }
  _fallbackProp(name) {
    const s = { p_rack: [3.1, 2.4, .85], p_bench: [2, .92, .8], p_pack: [1.4, .5, 1], p_desk: [1.6, .76, .8], p_safe: [.9, 1.5, .7], p_chute: [1, .3, 1], p_pegwall: [3.2, 1.9, .1], p_range: [2, 1.1, .6], p_shutter: [3.6, 3.6, .1], p_neon: [4, 1, .1], p_lamp: [.5, .3, .5], p_truck: [9, 2.8, 2.5] }[name] || [1, 1, 1];
    const g = new THREE.Group(), m = new THREE.Mesh(new THREE.BoxGeometry(...s), A.flatMat('fb_' + name, 0x6d737a));
    m.position.y = name === 'p_shutter' ? -s[1] / 2 : s[1] / 2; m.castShadow = m.receiveShadow = true; g.add(m); return g;
  }
  _fallbackBoxes(name) {
    const s = { p_rack: [3.1, 2.4, .85], p_bench: [2, .92, .8], p_pack: [1.4, .5, 1], p_desk: [1.6, .76, .8], p_safe: [.9, 1.5, .7], p_pegwall: [3.2, 1.9, .1], p_range: [2, 1.1, .6], p_truck: [9, 1.2, 2.5] }[name];
    return s ? [{ c: [0, s[1] / 2, 0], h: [s[0] / 2, s[1] / 2, s[2] / 2], q: [0, 0, 0, 1] }] : [];
  }
  // Station wieder abbauen (Laden eines kleineren Spielstands)
  unplace(st) {
    if (!st) return;
    st.obj.parent?.remove(st.obj); this.phys.removeColliders(st.cols);
    this.stations = this.stations.filter(s => s !== st);
    if (this.byType[st.type]) this.byType[st.type] = this.byType[st.type].filter(s => s !== st);
  }
  // Welt-Pose einer Marke einer Station
  markWorld(st, name, out = { p: new THREE.Vector3(), q: new THREE.Quaternion() }) {
    const m = st.marks[name]; st.obj.updateMatrixWorld(true);
    if (!m) { out.p.copy(st.obj.position); out.q.copy(st.obj.quaternion); return out; }
    out.p.copy(m.p).applyMatrix4(st.obj.matrixWorld); out.q.copy(st.obj.quaternion).multiply(m.q); return out;
  }
  // Pose für den Spawn
  spawnPose() { const s = this.spots.spot_spawn; return { p: s.p.clone(), yaw: new THREE.Euler().setFromQuaternion(s.q, 'YXZ').y }; }
}
