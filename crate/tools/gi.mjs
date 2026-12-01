// Vorberechnetes indirektes Licht (Lightmaps) für die statischen Gebäude – Rahmen um crate/blender/bake_gi.py.
//   node crate/tools/gi.mjs prep             → entpackte Kopien von hall/hall2/lab/shop nach work/crate-gi/src (Blender liest kein Meshopt)
//   Blender -b --factory-startup --python crate/blender/bake_gi.py [-- --samples 384 --only hall]   → work/crate-gi/bake/*
//   node crate/tools/gi.mjs apply [hall …]   → zweite UV (TEXCOORD_1) in die echten GLBs, Lightmaps als JPEG nach crate/assets/gi/,
//                                              Liste crate/assets/gi.json; danach wieder mit Meshopt packen
//   node crate/tools/gi.mjs all              → prep, Blender, apply hintereinander
// Die GLBs werden NICHT neu aus Blender exportiert: nur die Empfänger-Meshes bekommen TEXCOORD_1 (Ecken an UV-Nähten verdoppelt),
// alle Knoten, Namen, Marken, col-Quader und Props bleiben unverändert (Prüfung: Knotenliste vorher/nachher).
import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS, EXTMeshoptCompression } from '@gltf-transform/extensions';
import { MeshoptEncoder, MeshoptDecoder } from 'meshoptimizer';
import sharp from 'sharp';

await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const CRATE = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), REPO = path.dirname(CRATE);
const ASSETS = path.join(CRATE, 'assets'), WORK = path.join(REPO, 'work', 'crate-gi'), SRC = path.join(WORK, 'src'), BAKE = path.join(WORK, 'bake');
const FILES = ['hall', 'hall2', 'lab', 'shop'];
const BLENDER = '/Applications/Blender.app/Contents/MacOS/Blender';
const [cmd = 'all', ...rest] = process.argv.slice(2);
const only = rest.filter(a => !a.startsWith('--')).length ? rest.filter(a => !a.startsWith('--')) : FILES;

async function prep() {
  fs.mkdirSync(SRC, { recursive: true });
  for (const f of FILES) {
    const doc = await io.read(path.join(ASSETS, f + '.glb'));
    for (const e of doc.getRoot().listExtensionsUsed()) if (e.extensionName === 'EXT_meshopt_compression') e.dispose();
    // TEXCOORD_1 aus einem früheren Lauf entfernen (Blender soll die Ausgangslage sehen)
    for (const m of doc.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const a = p.getAttribute('TEXCOORD_1'); if (a) p.setAttribute('TEXCOORD_1', null); }
    await io.write(path.join(SRC, f + '.glb'), doc);
    console.log('prep', f);
  }
}

// Knotenliste (Name, Eltern, Extras, Mesh/Primitive-Zahl) für den Vorher/Nachher-Vergleich
const nodeList = doc => doc.getRoot().listNodes().map(n => { const p = n.getParentNode?.(); return `${n.getName()}|${p ? p.getName() : ''}|${JSON.stringify(n.getExtras())}|${n.getMesh() ? n.getMesh().listPrimitives().length : '-'}|${n.getTranslation()}|${n.getRotation()}|${n.getScale()}`; }).sort();

// UVs aus Blender (je Empfänger-Objekt: Dreiecke in Importreihenfolge, je Ecke Position (glTF-Welt) + UV) in die Primitive schreiben
function applyUV(doc, f, meta) {
  const buf = fs.readFileSync(path.join(BAKE, `${f}_uv.bin`)), F = new Float32Array(buf.buffer, buf.byteOffset, buf.byteLength / 4);
  const byName = new Map(doc.getRoot().listNodes().map(n => [n.getName(), n]));
  let changed = 0, bad = 0;
  for (const o of meta.objects) {
    const node = byName.get(o.name); if (!node || !node.getMesh()) { console.warn('  Knoten fehlt:', o.name); bad++; continue; }
    const W = node.getWorldMatrix(), tri = o.tris, base = o.offset;   // je Dreieck 3 × (x, y, z, u, v)
    const corner = (t, c) => base + (t * 3 + c) * 5;
    // Hash Position → Dreiecke (Ausweichweg, falls die Reihenfolge nicht passt)
    const key = (x, y, z) => `${Math.round(x * 500)},${Math.round(y * 500)},${Math.round(z * 500)}`;
    let hash = null;
    const mkHash = () => { hash = new Map(); for (let t = 0; t < tri; t++) { const k = [0, 1, 2].map(c => key(F[corner(t, c)], F[corner(t, c) + 1], F[corner(t, c) + 2])).sort().join('|'); if (!hash.has(k)) hash.set(k, t); } };
    let t0 = 0, miss = 0, viaHash = 0;
    for (const prim of node.getMesh().listPrimitives()) {
      const pos = prim.getAttribute('POSITION'), idx = prim.getIndices(), n = idx ? idx.getCount() : pos.getCount();
      const wp = new Float32Array(pos.getCount() * 3), e = [0, 0, 0];
      for (let i = 0; i < pos.getCount(); i++) { pos.getElement(i, e); const [x, y, z] = e; wp[i * 3] = W[0] * x + W[4] * y + W[8] * z + W[12]; wp[i * 3 + 1] = W[1] * x + W[5] * y + W[9] * z + W[13]; wp[i * 3 + 2] = W[2] * x + W[6] * y + W[10] * z + W[14]; }
      const vi = k => idx ? idx.getScalar(k) : k;
      const uvOf = new Float32Array(n * 2);
      for (let k = 0; k < n; k += 3) {
        const t = t0 + k / 3; let ok = t < tri;
        if (ok) for (let c = 0; c < 3 && ok; c++) { const v = vi(k + c), q = corner(t, c); ok = Math.abs(F[q] - wp[v * 3]) + Math.abs(F[q + 1] - wp[v * 3 + 1]) + Math.abs(F[q + 2] - wp[v * 3 + 2]) < 4e-3; }
        if (ok) { for (let c = 0; c < 3; c++) { const q = corner(t, c); uvOf[(k + c) * 2] = F[q + 3]; uvOf[(k + c) * 2 + 1] = F[q + 4]; } continue; }
        // Reihenfolge passt nicht → über Positionen suchen
        if (!hash) mkHash();
        const ks = [0, 1, 2].map(c => { const v = vi(k + c); return key(wp[v * 3], wp[v * 3 + 1], wp[v * 3 + 2]); });
        const tb = hash.get([...ks].sort().join('|'));
        if (tb === undefined) { miss++; for (let c = 0; c < 3; c++) { uvOf[(k + c) * 2] = 0; uvOf[(k + c) * 2 + 1] = 0; } continue; }
        viaHash++;
        for (let c = 0; c < 3; c++) { let best = 0, bd = 1e9; for (let d = 0; d < 3; d++) { const q = corner(tb, d), v = vi(k + c), dd = Math.abs(F[q] - wp[v * 3]) + Math.abs(F[q + 1] - wp[v * 3 + 1]) + Math.abs(F[q + 2] - wp[v * 3 + 2]); if (dd < bd) { bd = dd; best = d; } }
          const q = corner(tb, best); uvOf[(k + c) * 2] = F[q + 3]; uvOf[(k + c) * 2 + 1] = F[q + 4]; }
      }
      t0 += n / 3;
      // Ecken mit verschiedenen UVs an derselben Ecke trennen (Nähte), sonst gleiche Ecke behalten
      const remap = new Map(), src = [], uvs = [], newIdx = new Uint32Array(n);
      for (let k = 0; k < n; k++) {
        const v = vi(k), u = Math.round(Math.min(1, Math.max(0, uvOf[k * 2])) * 65535), w = Math.round(Math.min(1, Math.max(0, 1 - uvOf[k * 2 + 1])) * 65535);   // glTF: v nach unten
        const kk = v * 4294967296 + u * 65536 + w; let j = remap.get(kk);
        if (j === undefined) { j = src.length; remap.set(kk, j); src.push(v); uvs.push(u, w); }
        newIdx[k] = j;
      }
      for (const sem of prim.listSemantics()) {
        const a = prim.getAttribute(sem), T = a.getArray().constructor, sz = a.getElementSize(), arr = new T(src.length * sz), oa = a.getArray();
        for (let j = 0; j < src.length; j++) for (let c = 0; c < sz; c++) arr[j * sz + c] = oa[src[j] * sz + c];
        const na = doc.createAccessor().setType(a.getType()).setArray(arr).setNormalized(a.getNormalized()).setBuffer(a.getBuffer());
        prim.setAttribute(sem, na);
      }
      prim.setAttribute('TEXCOORD_1', doc.createAccessor().setType('VEC2').setArray(new Uint16Array(uvs)).setNormalized(true).setBuffer(pos.getBuffer()));
      const I = src.length > 65535 ? newIdx : Uint16Array.from(newIdx);
      prim.setIndices(doc.createAccessor().setType('SCALAR').setArray(I).setBuffer(pos.getBuffer()));
      changed++;
    }
    if (t0 !== tri) console.warn(`  ${o.name}: ${t0} Dreiecke im GLB, ${tri} aus Blender`);
    if (miss) { console.warn(`  ${o.name}: ${miss} Dreiecke ohne UV`); bad += miss > 4 ? 1 : 0; }
    if (viaHash) console.log(`  ${o.name}: ${viaHash} Dreiecke über Positionen zugeordnet`);
  }
  // verwaiste alte Accessoren aufräumen
  for (const a of doc.getRoot().listAccessors()) if (!a.listParents().some(p => p.propertyType !== 'Root')) a.dispose();
  return { changed, bad };
}

// HDR-Bake (float32 RGB, Zeilen von unten) → 8-bit-sRGB-JPEG mit Skalierung (Wert im Bild = (lin / scale) ^ (1/2.2) über sRGB-Kurve)
const lin2srgb = x => x <= .0031308 ? 12.92 * x : 1.055 * Math.pow(x, 1 / 2.4) - .055;
async function encodeMap(f, ch, res) {
  const p = path.join(BAKE, `${f}_${ch}.f32`); if (!fs.existsSync(p)) return null;
  const b = fs.readFileSync(p), F = new Float32Array(b.buffer, b.byteOffset, b.byteLength / 4), N = res * res;
  // Skalierung: 99,7 %-Wert der beleuchteten Texel → 0,9 (Spitzen dürfen sättigen)
  if (ch === 'ny') {   // Datenkarte (linear, ohne Skalierung): 0 = Decke, .5 = Wand, 1 = Boden
    const g = Buffer.alloc(N); for (let y = 0; y < res; y++) for (let x = 0; x < res; x++) g[y * res + x] = Math.round(Math.min(1, Math.max(0, F[((res - 1 - y) * res + x) * 4])) * 255);
    const name = `${f}_ny.png`; fs.mkdirSync(path.join(ASSETS, 'gi'), { recursive: true });
    await sharp(g, { raw: { width: res, height: res, channels: 1 } }).png({ compressionLevel: 9, palette: true }).toFile(path.join(ASSETS, 'gi', name));
    return { file: 'gi/' + name, scale: 1, bytes: fs.statSync(path.join(ASSETS, 'gi', name)).size };
  }
  const ls = []; for (let i = 0; i < N; i += 7) { const l = Math.max(F[i * 4], F[i * 4 + 1], F[i * 4 + 2]); if (l > 1e-5) ls.push(l); }
  ls.sort((a, b) => a - b); const top = ls.length ? ls[Math.floor(ls.length * .997)] : 1, scale = Math.max(1e-4, top / .9);
  const out = Buffer.alloc(N * 3);
  for (let y = 0; y < res; y++) for (let x = 0; x < res; x++) {
    const i = ((res - 1 - y) * res + x) * 4, o = (y * res + x) * 3;   // Blender-Pixel: unten zuerst → Bild oben zuerst
    for (let c = 0; c < 3; c++) out[o + c] = Math.round(Math.min(1, Math.max(0, lin2srgb(F[i + c] / scale))) * 255);
  }
  const name = `${f}_${ch}.jpg`;
  fs.mkdirSync(path.join(ASSETS, 'gi'), { recursive: true });
  await sharp(out, { raw: { width: res, height: res, channels: 3 } }).jpeg({ quality: 90, chromaSubsampling: '4:4:4', mozjpeg: true }).toFile(path.join(ASSETS, 'gi', name));
  // Vorschau zum Ansehen
  await sharp(out, { raw: { width: res, height: res, channels: 3 } }).resize(1024).png().toFile(path.join(WORK, `atlas_${f}_${ch}.png`));
  return { file: 'gi/' + name, scale: +scale.toPrecision(5), bytes: fs.statSync(path.join(ASSETS, 'gi', name)).size };
}

async function apply() {
  const manPath = path.join(ASSETS, 'gi.json'), man = fs.existsSync(manPath) ? JSON.parse(fs.readFileSync(manPath, 'utf8')) : { v: 1, files: {} };
  for (const f of only) {
    const metaPath = path.join(BAKE, `${f}_meta.json`); if (!fs.existsSync(metaPath)) { console.warn('kein Bake für', f); continue; }
    const meta = JSON.parse(fs.readFileSync(metaPath, 'utf8'));
    // Ausgangs-GLB: entpackte Kopie aus prep (ohne alte TEXCOORD_1), so bleibt apply wiederholbar
    const doc = await io.read(path.join(SRC, f + '.glb')), before = nodeList(doc);
    const { changed, bad } = applyUV(doc, f, meta);
    const after = nodeList(doc);
    if (before.join('\n') !== after.join('\n')) throw new Error(f + ': Knotenliste hat sich verändert');
    if (bad) throw new Error(f + ': ' + bad + ' Objekte ohne saubere Zuordnung');
    doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.QUANTIZE });
    const dst = path.join(ASSETS, f + '.glb'), old = fs.statSync(dst).size;
    await io.write(dst, doc);
    const maps = {};
    for (const ch of meta.channels) { const m = await encodeMap(f, ch, meta.res); if (m) maps[ch] = m; }
    man.files[f] = { res: meta.res, maps, gain: meta.gain || {} };
    console.log(`${f}: ${changed} Primitive mit Lightmap-UV, GLB ${old >> 10} → ${fs.statSync(dst).size >> 10} KB, Karten ${Object.entries(maps).map(([k, m]) => `${k} ${m.bytes >> 10} KB`).join(', ')}`);
  }
  fs.writeFileSync(manPath, JSON.stringify(man, null, 1));
}

if (cmd === 'prep' || cmd === 'all') await prep();
if (cmd === 'all') execFileSync(BLENDER, ['-b', '--factory-startup', '--python', path.join(CRATE, 'blender', 'bake_gi.py'), '--', ...rest], { stdio: 'inherit' });
if (cmd === 'apply' || cmd === 'all') await apply();
