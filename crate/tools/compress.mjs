// Letzter Schritt nach den Blender-Exporten: GLBs mit EXT_meshopt_compression packen (verlustfrei auf die schon quantisierten Daten).
// three.js entpackt mit MeshoptDecoder (assets.js). Bereits gepackte Dateien werden übersprungen.
//   node crate/tools/compress.mjs                 → alle crate/assets/*.glb
//   node crate/tools/compress.mjs a.glb b.glb …   → nur diese
// Pakete: crate/package.json (devDependencies) → einmalig `cd crate && npm install`
import fs from 'fs'; import path from 'path';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer';
await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const DIR = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', 'assets');
const files = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(DIR).filter(f => f.endsWith('.glb')).map(f => path.join(DIR, f));
let a = 0, b = 0;
for (const f of files) {
  const before = fs.statSync(f).size, doc = await io.read(f);
  if (doc.getRoot().listExtensionsUsed().some(e => e.extensionName === 'EXT_meshopt_compression')) { console.log(path.basename(f) + ': schon gepackt'); continue; }
  doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
  await io.write(f, doc);
  const after = fs.statSync(f).size; a += before; b += after;
  console.log(`${path.basename(f)}: ${before >> 10} KB → ${after >> 10} KB`);
}
if (a) console.log(`gesamt ${a >> 10} KB → ${b >> 10} KB`);
