// Aufsätze sichtbar? Jede Waffe × jeder passende Aufsatz (fitsMod) und Mehrfach-Kombinationen (je Halterung einer) im headless Chromium:
//  - Geometrie da: mod_<id> im GLB, Marke m_<slot> an der Waffe, kind(w, mods) enthält die Dreiecke des Aufsatzes (Bounding Box passt)
//  - Lage: Aufsatz ragt in die richtige Richtung (Optik nach oben, Mündung nach vorn, Griff nach unten, Seite nach außen, Magazin nach unten),
//    Mündungsmarke an der Laufspitze, Anlagefläche berührt die Waffe (schwebt nicht)
//  - Sichtbarkeit: ID-Render (Waffe + übrige Aufsätze rot, geprüfter Aufsatz grün, ohne Glas) aus 8 Blickwinkeln; Anteil sichtbarer Pixel
//    gegenüber dem Aufsatz allein, sichtbare Fläche in mm² (nicht winzig), Farbabstand zur Waffe ringsum oder freie Silhouette gegen den
//    Hintergrund (nicht schwarz auf schwarz, nicht sand auf sand)
//  - Kontaktbögen je Waffe (links, alle Einzel-Aufsätze und Kombinationen) als PNG
//  - Pistolen (eigene Aufsätze …_p): nichts durchdringt die Waffe (Lauf, Abzugbügel, Griff) außer an der Anlage; Halterungen dürfen gedreht sein
//    (Unterschiene der Vex P9/Duke 45, Griffwinkel bei m_mag) – Richtung/Anlage werden in der Marken-Drehung geprüft
//  - fest montierte Mündung (mdev): da ohne Mündungsaufsatz, weg mit Aufsatz (Hand, Werkbank, Tablett-Montage), wieder da nach dem Abnehmen
//   node crate/tools/modvis-test.mjs [ausgabeordner] [ids=falcon,vexp9]   → endet mit MODVIS OK
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] || 'work/crate-modvis'); fs.mkdirSync(out, { recursive: true });
const only = (process.argv.find(a => a.startsWith('ids=')) || '').slice(4).split(',').filter(Boolean);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; return c; };
page.on('pageerror', e => { fails++; console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')); });
page.on('console', m => { if (m.type() === 'error' && !/fonts\.g|favicon|status of 404/.test(m.text())) { fails++; console.log('  console: ' + m.text().slice(0, 300)); } });
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });

// Grenzwerte (gemessen an den gut sichtbaren Aufsätzen, siehe Bericht): sichtbarer Anteil links / bester Blickwinkel, Mindestfläche links
const LIM = { fracL: .55, fracBest: .75, areaL: 220, contrast: .06, sil: .25, contact: .0035 };

const res = await page.evaluate(async ({ only, LIM }) => {
  const THREE = await import('three'), A = await import('./js/assets.js'), D = await import('./js/data.js');
  const { RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js');
  const PX = 1600;   // Pixel je Meter (ID-Render, 0,625 mm je Pixel)
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); r.setPixelRatio(1);
  const lit = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); lit.setPixelRatio(1); lit.outputColorSpace = THREE.SRGBColorSpace; lit.toneMapping = THREE.ACESFilmicToneMapping;
  const pm = new THREE.PMREMGenerator(lit), env = pm.fromScene(new RoomEnvironment(), .04).texture;
  const isCol = o => !!(o.userData && (o.userData.col || /col(_?\d+)?$/.test(o.name)));
  const RED = new THREE.MeshBasicMaterial({ color: 0xff0000, side: THREE.DoubleSide }), GRN = new THREE.MeshBasicMaterial({ color: 0x00ff00, side: THREE.DoubleSide });
  const inv = o => new THREE.Matrix4().copy(o.matrixWorld).invert();
  // Meshes eines Wurzelobjekts relativ zur Wurzel (skip: Teilbaum auslassen), als [{geo, m, mat}] (mat = Spielmaterial)
  const meshesOf = (root, skip) => { const I = inv(root), outL = [];
    root.traverse(o => { if (!o.isMesh || isCol(o)) return; for (let p = o; p && p !== root; p = p.parent) if (isCol(p) || (skip && skip(p))) return;
      outL.push({ geo: o.geometry, m: new THREE.Matrix4().multiplyMatrices(I, o.matrixWorld), mat: A.material(Array.isArray(o.material) ? o.material[0] : o.material) }); });
    return outL; };
  const weaponMeshes = (wid, swapMag, noDev) => meshesOf(A.tpl('w_' + wid), (swapMag || noDev) ? (p => (swapMag && p.userData?.part === 'mag') || (noDev && A.isDev(p))) : null);
  const devMeshes = wid => { const r = A.tpl('w_' + wid), I = inv(r), o = []; r.traverse(n => { if (A.isDev(n)) n.traverse(m => { if (m.isMesh) o.push({ geo: m.geometry, m: new THREE.Matrix4().multiplyMatrices(I, m.matrixWorld), mat: A.material(m.material) }); }); }); return o; };
  const modMeshes = (wid, mid) => {   // Aufsatz an der Marke, wie kind() ihn setzt (Modellvariante über die Marken-Prop var)
    const K = A.kind('w:' + wid), at = K.marks['m_' + D.MODS[mid].slot], mr = A.modRoot(mid, at); if (!at || !mr) return null;
    const H = new THREE.Matrix4().compose(at.p, at.q, new THREE.Vector3(1, 1, 1));
    return meshesOf(mr).map(x => ({ ...x, m: new THREE.Matrix4().multiplyMatrices(H, x.m) }));
  };
  const toMesh = (x, mat) => { const m = new THREE.Mesh(x.geo, mat || x.mat); m.matrixAutoUpdate = false; m.matrix.copy(x.m); m.matrixWorldNeedsUpdate = true; return m; };
  // aus den Eckpunkten (die Bounding Box quantisierter Geometrie – KHR_mesh_quantization – ist bis ~1 mm ungenau)
  const bboxOf = list => { const b = new THREE.Box3(), v = new THREE.Vector3(); for (const x of list) { const P = x.geo.getAttribute('position'); for (let i = 0; i < P.count; i++) b.expandByPoint(v.fromBufferAttribute(P, i).applyMatrix4(x.m)); } return b; };
  const triCount = list => list.reduce((s, x) => s + (x.geo.index ? x.geo.index.count : x.geo.getAttribute('position').count) / 3, 0);
  const tris = list => { const t = []; const v = new THREE.Vector3();
    for (const x of list) { const P = x.geo.getAttribute('position'), idx = x.geo.index, n = idx ? idx.count : P.count;
      const pt = i => v.fromBufferAttribute(P, idx ? idx.getX(i) : i).applyMatrix4(x.m).clone();
      for (let i = 0; i < n; i += 3) t.push(new THREE.Triangle(pt(i), pt(i + 1), pt(i + 2))); }
    return t; };
  const verts = list => { const o = []; for (const x of list) { const P = x.geo.getAttribute('position'); for (let i = 0; i < P.count; i++) o.push(new THREE.Vector3().fromBufferAttribute(P, i).applyMatrix4(x.m)); } return o; };
  // Blickwinkel: L = linke Waffenseite (+z im GLB), R, T(oben), B(unten), F(vorn, Mündung), K(hinten), LT/LB schräg
  const VIEWS = { L: [0, 0, 1], R: [0, 0, -1], T: [0, 1, 0], B: [0, -1, 0], F: [1, 0, 0], K: [-1, 0, 0], LT: [0, .7, .7], LB: [0, -.7, .7] };
  const cams = {};
  const camFor = (dir, box) => {   // orthografische Kamera, die box aus Richtung dir zeigt; Pixelmaß fest (PX)
    const d = new THREE.Vector3(...dir).normalize(), up = Math.abs(d.y) > .9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0);
    const c = box.getCenter(new THREE.Vector3()), R = box.getSize(new THREE.Vector3()).length() / 2 + .02;
    const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, .01, R * 4); cam.up.copy(up); cam.position.copy(c).addScaledVector(d, R * 2); cam.lookAt(c); cam.updateMatrixWorld(true);
    const V = cam.matrixWorldInverse, pts = []; for (const x of [box.min.x, box.max.x]) for (const y of [box.min.y, box.max.y]) for (const z of [box.min.z, box.max.z]) pts.push(new THREE.Vector3(x, y, z).applyMatrix4(V));
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity; for (const p of pts) { x0 = Math.min(x0, p.x); x1 = Math.max(x1, p.x); y0 = Math.min(y0, p.y); y1 = Math.max(y1, p.y); }
    x0 -= .01; x1 += .01; y0 -= .01; y1 += .01;
    cam.left = x0; cam.right = x1; cam.top = y1; cam.bottom = y0; cam.updateProjectionMatrix();
    return { cam, w: Math.max(8, Math.round((x1 - x0) * PX)), h: Math.max(8, Math.round((y1 - y0) * PX)) };
  };
  const rt = new THREE.WebGLRenderTarget(16, 16); let buf = new Uint8Array(4);
  const idRender = (scene, C) => { rt.setSize(C.w, C.h); r.setRenderTarget(rt); r.setClearColor(0x000000, 1); r.clear(); r.render(scene, C.cam); r.setRenderTarget(null);
    if (buf.length < C.w * C.h * 4) buf = new Uint8Array(C.w * C.h * 4); r.readRenderTargetPixels(rt, 0, 0, C.w, C.h, buf); return buf.slice(0, C.w * C.h * 4); };
  const count = (px, ch) => { let n = 0; for (let i = 0; i < px.length; i += 4) if (px[i + ch] > 127 && px[i + (ch === 1 ? 0 : 1)] < 128) n++; return n; };
  const litRender = (scene, C) => { lit.setSize(C.w, C.h, false); lit.setClearColor(0x000000, 0); lit.render(scene, C.cam); const g = document.createElement('canvas'); g.width = C.w; g.height = C.h; const x = g.getContext('2d'); x.drawImage(lit.domElement, 0, 0); return x.getImageData(0, 0, C.w, C.h).data; };
  const litScene = () => { const s = new THREE.Scene(); s.environment = env; s.add(new THREE.HemisphereLight(0xffffff, 0x555555, 1.2)); const dl = new THREE.DirectionalLight(0xffffff, 2.2); dl.position.set(.4, 1, .8); s.add(dl); return s; };

  const rows = [], sheets = {};
  const DIR = { optic: [0, 1, 0], muzzle: [1, 0, 0], under: [0, -1, 0], side: [0, 0, 1], mag: [0, -1, 0] };   // Richtung im Rahmen der Marke (wird mit at.q gedreht)
  // Dreieck-Dreieck-Schnitt (Kante des einen durch das andere), für die Durchdringungsprüfung der Pistolen-Aufsätze
  const _ray = new THREE.Ray(), _hit = new THREE.Vector3();
  // Schnittpunkt einer Kante von A1 mit T2, dessen Lage entlang dv über lim liegt (außerhalb der Anlage) → Punkt, sonst null
  const edgeHits = (A1, T2, dv, lim) => { for (const [a, b] of [[A1.a, A1.b], [A1.b, A1.c], [A1.c, A1.a]]) { const L = a.distanceTo(b); if (L < 1e-7) continue; _ray.origin.copy(a); _ray.direction.copy(b).sub(a).divideScalar(L);
    if (_ray.intersectTriangle(T2.a, T2.b, T2.c, false, _hit) && _hit.distanceTo(a) <= L && _hit.dot(dv) > lim) return _hit.clone(); } return null; };
  const triBox = t => new THREE.Box3().setFromPoints([t.a, t.b, t.c]);
  const devRows = [];
  const wids = only.length ? only : D.WEAPON_IDS;
  for (const wid of wids) {
    const W = D.WEAPONS[wid], K0 = A.kind('w:' + wid), fit = D.MOD_IDS.filter(m => D.fitsMod(wid, m));
    const wBase = weaponMeshes(wid, false, true), wBox = bboxOf(wBase);   // Laufspitze ohne fest montierte Mündung (m_muzzle sitzt am Laufende)
    // fest montierte Mündung: in kind(w) enthalten, mit jedem Mündungsaufsatz weg (Dreiecke + vorderste Spitze)
    const dev = devMeshes(wid);
    if (dev.length) {
      const dr = { wid, mid: 'mdev', slot: 'muzzle', combo: '', err: [] }, dT = triCount(dev), kT = K => K.parts.reduce((s, p) => s + p.geometry.index.count / 3, 0);
      const mz = fit.filter(m => D.MODS[m].slot === 'muzzle');
      if (!W.mounts.includes('muzzle')) dr.err.push('Mündungsteil an einer Waffe ohne Mündungs-Halterung');
      if (Math.abs(kT(K0) - triCount(weaponMeshes(wid, false, false))) > .5) dr.err.push('kind(w) ohne Mündungsteil');
      for (const m of mz) { const K = A.kind('w:' + wid, [m]), want = triCount(weaponMeshes(wid, false, true)) + triCount(modMeshes(wid, m) || []);
        if (Math.abs(kT(K) - want) > .5) dr.err.push(`mit ${m}: ${kT(K)} statt ${want} Dreiecke (Mündungsteil nicht weg?)`); }
      const at = K0.marks.m_muzzle, dB = bboxOf(dev); dr.dev = +((dB.max.x - dB.min.x) * 1000).toFixed(0);
      if (at && Math.abs(at.p.x - dB.min.x) > .007) dr.err.push(`m_muzzle ${((at.p.x - dB.min.x) * 1000).toFixed(1)} mm vom Anfang des Mündungsteils`);
      dr.tris = dT; devRows.push(dr);
    }
    // Kombinationen: jeder Aufsatz einzeln + je Halterung einer (reihum, bis jeder Aufsatz einmal in einer Kombination war)
    const bySlot = {}; for (const m of fit) (bySlot[D.MODS[m].slot] ||= []).push(m);
    const slots = Object.keys(bySlot), nC = slots.length > 1 ? Math.max(...slots.map(s => bySlot[s].length)) : 0;
    const combos = fit.map(m => [m]); for (let i = 0; i < nC; i++) combos.push(slots.map(s => bySlot[s][i % bySlot[s].length]));
    const tiles = [{ name: W.name, mods: [] }];
    for (const mods of combos) {
      const swap = mods.some(m => D.MODS[m].slot === 'mag'), noDev = mods.some(m => D.MODS[m].slot === 'muzzle'), wM = weaponMeshes(wid, swap, noDev), wTris = tris(wM);
      const placed = {}; for (const m of mods) placed[m] = modMeshes(wid, m);
      const K = A.kind('w:' + wid, mods), all = [...wM]; for (const m of mods) if (placed[m]) all.push(...placed[m]);
      const box = bboxOf(all);
      tiles.push({ name: mods.join(' + '), mods });
      for (const mid of mods) {
        const slot = D.MODS[mid].slot, row = { wid, mid, slot, combo: mods.length > 1 ? mods.join('+') : '', err: [] };
        const mList = placed[mid], at = K0.marks['m_' + slot];
        if (!A.tpl('mod_' + mid)) { row.err.push('mod_' + mid + ' fehlt im GLB'); rows.push(row); continue; }
        if (!at) { row.err.push('Marke m_' + slot + ' fehlt'); rows.push(row); continue; }
        // im zusammengesetzten Modell enthalten? (Dreiecke + Bounding Box)
        const mBox = bboxOf(mList), solid = mList.filter(x => !x.mat.transparent);
        const want = triCount(wM) + mods.reduce((s, m) => s + triCount(placed[m] || []), 0), have = K.parts.reduce((s, p) => s + p.geometry.index.count / 3, 0);
        if (Math.abs(want - have) > .5) row.err.push(`kind(): ${have} statt ${want} Dreiecke`);
        if (!K.bbox.clone().expandByScalar(.001).containsBox(mBox)) row.err.push('kind(): Aufsatz außerhalb der Darstellung ' + JSON.stringify([K.bbox.min, K.bbox.max, mBox.min, mBox.max].map(v => v.toArray().map(x => +(x * 1000).toFixed(1)))));
        // Richtung: Mitte des Aufsatzes liegt auf der richtigen Seite der Marke (Richtung im Rahmen der Marke)
        const dv = new THREE.Vector3(...DIR[slot]).applyQuaternion(at.q), c = mBox.getCenter(new THREE.Vector3()), ext = mBox.getSize(new THREE.Vector3());
        row.dir = +(c.clone().sub(at.p).dot(dv) * 1000).toFixed(1);
        if (row.dir < 2) row.err.push(`ragt nicht in Richtung (${dv.toArray().map(v => v.toFixed(2)).join(', ')}) (${row.dir} mm)`);
        if (Math.max(ext.x, ext.y, ext.z) < .02) row.err.push('winzig (< 2 cm)');
        // Mündung: Marke an der Laufspitze (vorderster Punkt der Waffe ohne Aufsätze, ±12 mm)
        if (slot === 'muzzle') { row.tip = +((at.p.x - wBox.max.x) * 1000).toFixed(1); if (Math.abs(row.tip) > 12) row.err.push(`m_muzzle ${row.tip} mm von der Laufspitze`); }
        // Anlage: Scheibe am Befestigungsende (8 mm) + Rand muss Waffen-Dreiecke schneiden (sonst schwebt der Aufsatz)
        const vs = verts(solid), lo = Math.min(...vs.map(v => v.dot(dv))), sl = new THREE.Box3();
        for (const v of vs) if (v.dot(dv) <= lo + .008) sl.expandByPoint(v);
        let gap = Infinity; for (const e of [.0005, .0015, .0025, LIM.contact]) { const bx = sl.clone().expandByScalar(e); if (wTris.some(t => bx.intersectsTriangle(t))) { gap = e; break; } }
        row.gap = gap === Infinity ? '>' + LIM.contact * 1000 : +(gap * 1000).toFixed(1);
        if (gap === Infinity) row.err.push('schwebt (keine Anlage an der Waffe)');
        // Pistolen-Aufsätze: außerhalb der Anlage (6 mm in Richtung dv, Magazin 9 mm: steckt im Griff) schneidet der Aufsatz die Waffe nirgends
        // (Lauf, Abzugbügel, Griff, Rahmen) – Schnittpunkte Kante×Dreieck in beide Richtungen
        if (D.MODS[mid].fits.length === 1 && D.MODS[mid].fits[0] === 'pistol') {
          const lim = lo + (slot === 'mag' ? .009 : .006), mt = tris(solid).filter(t => Math.max(t.a.dot(dv), t.b.dot(dv), t.c.dot(dv)) > lim), mbb = new THREE.Box3(); for (const t of mt) mbb.union(triBox(t));
          const near = wTris.filter(t => triBox(t).intersectsBox(mbb)); let pen = 0;
          const at0 = [], iq = at.q.clone().invert();
          for (const t of mt) { const tb = triBox(t); for (const u of near) { if (!tb.intersectsBox(triBox(u))) continue; const h = edgeHits(t, u, dv, lim) || edgeHits(u, t, dv, lim); if (h) { pen++; if (at0.length < 4) at0.push(h.sub(at.p).applyQuaternion(iq).toArray().map(v => +(v * 1000).toFixed(1))); break; } } }
          row.pen = pen; if (pen) row.err.push(`durchdringt die Waffe (${pen} Dreiecke außerhalb der Anlage, z. B. bei ${JSON.stringify(at0)} mm im Marken-Rahmen)`);
        }
        // Sichtbarkeit aus 8 Blickwinkeln
        const occ = new THREE.Scene(), alone = new THREE.Scene();
        for (const x of wM) occ.add(toMesh(x, RED));
        for (const m of mods) if (m !== mid) for (const x of placed[m] || []) if (!x.mat.transparent) occ.add(toMesh(x, RED));
        for (const x of solid) { occ.add(toMesh(x, GRN)); alone.add(toMesh(x, GRN)); }
        row.frac = {}; let best = 0;
        for (const [vn, dir] of Object.entries(VIEWS)) {
          const C = camFor(dir, box), a = count(idRender(alone, C), 1), pxv = idRender(occ, C), v = count(pxv, 1);
          const f = a ? v / a : 0; row.frac[vn] = +f.toFixed(2); best = Math.max(best, f);
          if (vn === 'L') { row.areaL = Math.round(v / (PX * PX) * 1e6); cams.L = C; row._mask = pxv; }
        }
        row.best = +best.toFixed(2);
        if (row.frac.L < LIM.fracL) row.err.push(`links nur ${Math.round(row.frac.L * 100)} % sichtbar`);
        if (best < LIM.fracBest) row.err.push(`höchstens ${Math.round(best * 100)} % sichtbar`);
        if (row.areaL < LIM.areaL) row.err.push(`links nur ${row.areaL} mm² sichtbar`);
        // Erkennbarkeit (links, echte Materialien): Helligkeitsabstand zur Waffe ringsum oder freie Silhouette gegen den Hintergrund
        const C = cams.L, mask = row._mask; delete row._mask;
        const ls = litScene(); for (const p of K.parts) { const mm = new THREE.Mesh(p.geometry, p.material); ls.add(mm); }
        const img = litRender(ls, C), Wd = C.w, Ht = C.h;
        const idx = (x, y) => ((Ht - 1 - y) * Wd + x) * 4, mIdx = (x, y) => (y * Wd + x) * 4;   // readPixels: unten links; Canvas: oben links
        const isM = (x, y) => mask[mIdx(x, y) + 1] > 127 && mask[mIdx(x, y)] < 128, isW = (x, y) => mask[mIdx(x, y)] > 127;
        const mS = [0, 0, 0], rS = [0, 0, 0]; let mN = 0, rN = 0, edge = 0, free = 0;
        const add = (S, i) => { S[0] += img[i] / 255; S[1] += img[i + 1] / 255; S[2] += img[i + 2] / 255; };
        for (let y = 2; y < Ht - 2; y++) for (let x = 2; x < Wd - 2; x++) {
          if (isM(x, y)) { add(mS, idx(x, y)); mN++;
            let bd = false, bg = false; for (const [dx, dy] of [[2, 0], [-2, 0], [0, 2], [0, -2]]) { const xx = x + dx, yy = y + dy; if (!isM(xx, yy)) { bd = true; if (!isW(xx, yy)) bg = true; } }
            if (bd) { edge++; if (bg) free++; } }
          else if (isW(x, y)) { let near = false; for (let d = -5; d <= 5 && !near; d += 5) for (let e = -5; e <= 5 && !near; e += 5) if (isM(Math.min(Wd - 1, Math.max(0, x + d)), Math.min(Ht - 1, Math.max(0, y + e)))) near = true; if (near) { add(rS, idx(x, y)); rN++; } }
        }
        // Farbabstand der mittleren Farben (sRGB 0…1, euklidisch / √3): Aufsatz gegen die Waffe ringsum (5 px)
        const mC = mS.map(v => v / Math.max(1, mN)), rC = rS.map(v => v / Math.max(1, rN));
        row.sil = edge ? +(free / edge).toFixed(2) : 0;
        row.contrast = rN ? +(Math.hypot(mC[0] - rC[0], mC[1] - rC[1], mC[2] - rC[2]) / Math.sqrt(3)).toFixed(2) : 1;
        if (row.contrast < LIM.contrast && row.sil < LIM.sil) row.err.push(`kaum zu unterscheiden (Kontrast ${row.contrast}, freie Kante ${Math.round(row.sil * 100)} %)`);
        rows.push(row);
      }
      // Aufsätze untereinander: Bounding-Box-Überschneidung (Anteil am kleineren)
      for (let i = 0; i < mods.length; i++) for (let j = i + 1; j < mods.length; j++) {
        const a = bboxOf(placed[mods[i]] || []), b = bboxOf(placed[mods[j]] || []), I = a.clone().intersect(b);
        if (I.isEmpty()) continue; const vol = bb => { const s = bb.getSize(new THREE.Vector3()); return s.x * s.y * s.z; };
        const f = vol(I) / Math.min(vol(a), vol(b)); if (f > .2) rows.push({ wid, mid: mods[i] + '×' + mods[j], slot: '-', combo: mods.join('+'), err: [`Aufsätze ineinander (${Math.round(f * 100)} %)`] });
      }
    }
    // Kontaktbogen (links, echte Materialien)
    const box = new THREE.Box3(); for (const t of tiles) box.union(A.kind('w:' + wid, t.mods).bbox);
    const C = camFor([0, 0, 1], box.expandByScalar(.01)), sc = Math.min(1, 560 / C.w), tw = Math.round(C.w * sc), th = Math.round(C.h * sc) + 26;
    const cols = 3, sheet = document.createElement('canvas'); sheet.width = cols * tw; sheet.height = Math.ceil(tiles.length / cols) * th + 40;
    const g = sheet.getContext('2d'); g.fillStyle = '#e9e6de'; g.fillRect(0, 0, sheet.width, sheet.height); g.fillStyle = '#1d1d1f'; g.font = 'bold 26px sans-serif'; g.fillText(`${W.name} (${wid}) – ${W.cls} – mounts: ${W.mounts.join(', ') || '–'}`, 12, 29);
    tiles.forEach((t, i) => {
      const s = litScene(); for (const p of A.kind('w:' + wid, t.mods).parts) s.add(new THREE.Mesh(p.geometry, p.material));
      lit.setSize(C.w, C.h, false); lit.setClearColor(0xe9e6de, 1); lit.render(s, C.cam);
      const x = (i % cols) * tw, y = 40 + Math.floor(i / cols) * th; g.drawImage(lit.domElement, x, y + 22, tw, th - 26);
      g.fillStyle = '#1d1d1f'; g.font = '16px sans-serif'; g.fillText(t.mods.length ? t.mods.map(m => D.MODS[m].name).join(' + ') : 'ohne Aufsatz', x + 8, y + 17);
    });
    sheets[wid] = sheet.toDataURL('image/png');
  }
  return { rows, sheets, devRows };
}, { only, LIM });

for (const [wid, url] of Object.entries(res.sheets)) { const p = path.join(out, 'modvis-' + wid + '.png'); fs.writeFileSync(p, Buffer.from(url.split(',')[1], 'base64')); }
console.log('Kontaktbögen: ' + out + '/modvis-<waffe>.png (' + Object.keys(res.sheets).length + ')');
console.log('Waffe       Aufsatz   Slot    Komb. L    best  mm²  dir  gap  kontr sil  Fehler');
for (const r of res.rows) console.log([r.wid.padEnd(10), r.mid.padEnd(9), r.slot.padEnd(7), r.combo ? 'K' : ' ', String(r.frac?.L ?? '').padEnd(4), String(r.best ?? '').padEnd(4), String(r.areaL ?? '').padStart(5),
  String(r.dir ?? '').padStart(5), String(r.gap ?? '').padStart(4), String(r.contrast ?? '').padStart(5), String(r.sil ?? '').padStart(4), r.err.length ? '✗ ' + r.err.join('; ') : '✓'].join(' '));
for (const r of res.devRows) console.log(`Mündungsteil ${r.wid.padEnd(10)} ${String(r.dev).padStart(3)} mm ${String(r.tris).padStart(4)} Dreiecke ${r.err.length ? '✗ ' + r.err.join('; ') : '✓'}`);
fs.writeFileSync(path.join(out, 'modvis.json'), JSON.stringify(res.rows, null, 1));
// Im Spiel: dieselbe Darstellung in Hand, an der Werkbank (Anbauen), in der Tablett-Montage (Aufsatz-Magazin ersetzt das Werksmagazin)
// und beim Koop-Gast (Personal trägt eine Waffe mit Aufsätzen)
const game = await page.evaluate(async () => {
  const A = __cc, As = await import('./js/assets.js'); A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); A.eco.S.tut = 99; A.eco.S.xp = 1e6; A.eco.S.money = 1e6;
  const tri = o => { let n = 0; o.traverse(m => { if (m.isMesh) n += m.geometry.index.count / 3; }); return n; }, kTri = K => K.parts.reduce((s, p) => s + p.geometry.index.count / 3, 0);
  const r = {}, Q = new (A.camera.quaternion.constructor)(), mods = ['scope4', 'supp_r', 'vgrip', 'light', 'drum'];
  const it = A.items.create('w:falcon', mods); r.item = it.K.id === As.kindId('w:falcon', mods) && kTri(it.K) > kTri(As.kind('w:falcon'));
  A.items.free(it, A.player.pos.clone().setY(.4), Q); A.interact.take(it); A.interact._view();
  r.hand = Math.max(0, ...A.interact.view.children.map(tri)) >= kTri(it.K);
  // Werkbank: Waffe hängt, Aufsatz anbauen → Darstellung wechselt
  const S = A.stations, b = S.benches[0], w = A.items.create('w:kestrel'); S.hangOn(b, w, -1, true);
  const m = A.items.create('m:laser'); r.attach = S.attachMod(b, m, w) && w.K.mods.includes('laser') && kTri(w.K) > kTri(As.kind('w:kestrel'));
  // Tablett-Montage mit Trommelmagazin
  const ids = new Set(A.items.map.keys()); S.startKit(b, 'hornet'); const a = b.asm; a.auto = false; a.mods = [];
  S._modStep(b, 'drum', null); const magG = a.list.find(x => x.part === 'mag')?.g;
  for (const x of a.list) x.t = .99; a.step = a.list.length; S._updateBench(b, .1);
  const made = [...A.items.map.values()].find(x => !ids.has(x.id) && x.key === 'w:hornet');
  r.trayHide = !!magG && !magG.visible; r.trayItem = !!made && made.mods.join() === 'drum';
  // Koop: Figuren-Zeile des Hosts enthält die Aufsätze, der Gast baut daraus kind(key, mods)
  const { Sync } = await import('./js/coopsync.js'), host = new Sync({ app: A }), guest = new Sync({ app: A });
  const fake = { obj: { parent: A.scene, visible: true, position: { y: 0 } }, role: 'staff', pos: { x: 0, z: 0 }, heading: 0, carry: [A.items.create('w:falcon', ['reddot', 'comp']), A.items.create('a:a9')] };
  const W = A.staff?.workers || []; W.push(fake); const rows = host.figs(); W.splice(W.indexOf(fake), 1);
  const row = rows.find(x => x[12]?.includes('w:falcon')); guest.applyFigs([row]); const pup = [...guest.puppets.values()][0];
  r.coop = !!pup && pup.carry[0].K.id === As.kindId('w:falcon', ['reddot', 'comp']) && pup.carry[1].K.id === 'a:a9';
  // fest montierte Mündung: Werkbank anbauen → weg, abnehmen → wieder da (Falcon-Feuerdämpfer, vorderste Spitze der Darstellung)
  const tipOf = K => K.bbox.max.x, f = A.items.create('w:falcon'); S.hangOn(b, f, -1, true); const t0 = tipOf(f.K), n0 = kTri(f.K);
  S.attachMod(b, A.items.create('m:supp_r'), f); const supOn = f.K.mods.includes('supp_r');
  const devGone = kTri(f.K) - kTri(As.kind('m:supp_r')) < n0 - 50;
  S.removeMod(b, f); r.devBench = { supOn, devGone, back: !f.K.mods.length && kTri(f.K) === n0 && Math.abs(tipOf(f.K) - t0) < 1e-6 };
  // Tablett-Montage: Mündungsaufsatz fliegt an, das Mündungsteil am Lauf verschwindet; Pistole mit Langmagazin-Variante (Viper)
  const ids2 = new Set(A.items.map.keys()); S.startKit(b, 'kestrel'); const a2 = b.asm; a2.auto = false; a2.mods = [];
  S._modStep(b, 'supp_r', null); const devG = a2.list.find(x => x.dev)?.dev;
  for (const x of a2.list) x.t = .99; a2.step = a2.list.length; S._updateBench(b, .1);
  const made2 = [...A.items.map.values()].find(x => !ids2.has(x.id) && x.key === 'w:kestrel');
  r.devTray = !!devG && !devG.visible && !!made2 && made2.mods.join() === 'supp_r';
  const v = A.items.create('w:viper', ['extmag_p']), vK = As.kind('w:viper', ['extmag_p']);
  r.viperLong = v.K.id === vK.id && vK.bbox.min.y < As.kind('w:viper').bbox.min.y - .03;   // lange Verlängerung reicht deutlich unter das Werksmagazin
  return r;
});
ok(game.item, 'Ware mit Aufsätzen: eigene Darstellung mit mehr Dreiecken als die nackte Waffe');
ok(game.hand, 'Hand-Ansicht zeigt die Waffe samt allen Aufsätzen');
ok(game.attach, 'Werkbank: angebauter Laser erscheint an der hängenden Waffe');
ok(game.trayHide && game.trayItem, 'Tablett-Montage: Trommel fliegt an, Werksmagazin verschwindet, fertige Waffe trägt die Trommel ' + JSON.stringify(game));
ok(game.coop, 'Koop-Gast: getragene Ware behält die Aufsätze');
ok(game.devBench.supOn && game.devBench.devGone && game.devBench.back, 'Werkbank: Feuerdämpfer verschwindet mit Schalldämpfer, kommt beim Abnehmen zurück ' + JSON.stringify(game.devBench));
ok(game.devTray, 'Tablett-Montage: Mündungsbremse am Lauf verschwindet, sobald der Schalldämpfer anfliegt');
ok(game.viperLong, 'Viper: verlängertes Pistolenmagazin nutzt die lange Variante (m_mag var=long)');
const devBad = res.devRows.filter(r => r.err.length);
ok((only.length || res.devRows.length >= 8) && !devBad.length, `${res.devRows.length} Waffen mit fest montierter Mündung: in kind(w), mit Mündungsaufsatz weg, m_muzzle am Laufende`);

const bad = res.rows.filter(r => r.err.length), singles = res.rows.filter(r => !r.combo).length;
ok(res.rows.length > 0, `${singles} Einzel-Prüfungen (Waffe × Aufsatz) und ${res.rows.length - singles} in Kombinationen`);
ok(!bad.length, bad.length ? `${bad.length} Aufsätze nicht richtig sichtbar` : 'alle Aufsätze sichtbar, an der Marke, richtig ausgerichtet');
console.log(fails ? 'MODVIS FAIL' : 'MODVIS OK');
await browser.close(); srv.close(); process.exit(fails ? 1 : 0);
