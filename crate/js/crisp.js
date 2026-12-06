// Schrift auf Texturen scharf (Leon 06.12.2026 „Grafik Mittel, warum ist das noch unscharf?“ – Bau-Tafel aus 2–3 m):
// Canvas-Texturen (Tafeln, Klemmbrett, Lieferscheine, Schilder, Etiketten) erscheinen meist etwas kleiner als ihre Pixel (768 px Tafel → ~500 px
// am Schirm). Die Grafikkarte mischt dann schon die halb so große Mipmap-Stufe ein (trilinear) – feine Schrift wird matschig, obwohl genug
// Bildpunkte da wären. Hier: Materialien mit Canvas-Textur als map/emissiveMap lesen sie mit LOD-Bias −0,8 (eine knappe Stufe schärfer).
// Bis ~2× Verkleinerung kommt so die volle Stufe; weiter weg bleibt Mipmapping aktiv (kein Flimmern). Andere Texturen (Holz, Beton) unverändert.
// Technik: Schalter CRISP_MAP in material.defines (gehört zum Shader-Schlüssel), gesetzt beim Anlegen des Materials (Material.setValues).
// Wird eine Canvas-Textur erst später zugewiesen (m.map = tex), dort crisp(m) aufrufen. (Kein onBeforeRender-Haken: batch.js bündelt nur Meshes ohne eigenen.) Muss vor allen anderen Modulen geladen werden (main.js: erster Import).
import * as THREE from 'three';

const BIAS = '-.8';
const C = THREE.ShaderChunk;
if (!C.map_fragment.includes('CRISP_MAP')) {
  C.map_fragment = C.map_fragment.replace('texture2D( map, vMapUv )', `texture2D( map, vMapUv\n#ifdef CRISP_MAP\n, ${BIAS}\n#endif\n)`);
  C.emissivemap_fragment = C.emissivemap_fragment.replace('texture2D( emissiveMap, vEmissiveMapUv )', `texture2D( emissiveMap, vEmissiveMapUv\n#ifdef CRISP_MAP\n, ${BIAS}\n#endif\n)`);
}
const isText = t => !!t?.isCanvasTexture && t.userData?.crisp !== false;   // tex.userData.crisp = false: ausnehmen (z. B. Verläufe, Blut)
export function crisp(m) {
  if (!m || m.isShaderMaterial || m.defines?.CRISP_MAP !== undefined) return m;
  m.defines = { ...(m.defines || {}), CRISP_MAP: '' }; m.needsUpdate = true; return m;
}
const set0 = THREE.Material.prototype.setValues;
THREE.Material.prototype.setValues = function (v) { set0.call(this, v); if (isText(this.map) || isText(this.emissiveMap)) crisp(this); };
