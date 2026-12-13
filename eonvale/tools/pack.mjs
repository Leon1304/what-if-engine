// Packt die Blender-Exporte (assets/raw/*.glb) für das Spiel: Farben als Wurzel in 8 Bit, Punkte zusammengefasst, quantisiert, meshopt-komprimiert → assets/*.glb
//   einmalig: npm install --prefix eonvale @gltf-transform/core@4 @gltf-transform/extensions@4 @gltf-transform/functions@4 meshoptimizer     dann: node eonvale/tools/pack.mjs
import fs from 'fs'; import path from 'path'; import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions'; import { weld, quantize, reorder, prune, dedup } from '@gltf-transform/functions'; import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer';
await MeshoptEncoder.ready; const A = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', 'assets'), io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder }); let sum = 0; const Q = 5;   // Farbstufen: gröber = kleinere Dateien, auf kleinen Flächen nicht zu sehen
for (const f of fs.readdirSync(path.join(A, 'raw')).filter(f => f.endsWith('.glb'))) {
  const doc = await io.read(path.join(A, 'raw', f)); for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) {
    const c = p.getAttribute('COLOR_0'), n = c.getCount(), o = new Uint8Array(n * 4), e = []; for (let i = 0; i < n; i++) { c.getElement(i, e); for (let k = 0; k < 3; k++) o[i * 4 + k] = Math.min(255, Math.round(Math.sqrt(Math.min(1, Math.max(0, e[k]))) * 255 / Q) * Q); o[i * 4 + 3] = 255; }
    p.setAttribute('COLOR_0', doc.createAccessor().setType('VEC4').setArray(o).setNormalized(true)); for (const s of p.listSemantics()) if (!['POSITION', 'COLOR_0'].includes(s)) p.setAttribute(s, null);
  }
  await doc.transform(prune({ keepAttributes: true, keepExtras: true }), weld(), dedup({ propertyTypes: ['Accessor', 'Mesh'] }), reorder({ encoder: MeshoptEncoder }), quantize({ quantizePosition: f === 'common.glb' ? 14 : 11, quantizationVolume: 'mesh' }));
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE }); const out = path.join(A, f); await io.write(out, doc); const s = fs.statSync(out).size; sum += s; console.log(f, s >> 10, 'KB');
} console.log('gesamt', sum >> 10, 'KB');
