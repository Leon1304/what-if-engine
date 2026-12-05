// Schärfe-Prüfung je Grafikstufe (Leon 05.12.2026: „bei allen Grafikeinstellungen immer alles scharf, auch was weiter weg ist“).
// Fotografiert feste Blicke (Halle quer, Tore, Diagonale, von oben, Hof) auf Niedrig/Mittel/Hoch und eine Referenz (Niedrig doppelt so fein
// gerendert, vom Browser verkleinert). Entfernung je Bildkachel per Strahl; je Kachel wird verglichen:
//   Schärfe   = feines Band (1–2 px) je grobem Band, Stufe / Referenz → Unschärfe < 1 (Helligkeit/Farbkorrektur zählen nicht)
//   Störung   = fremde Feinheiten (Pixelsplitter, Treppen, Rauschen) je Referenz-Feinheit (nur Anzeige: Staub/Korn/Rauch zählen mit)
//   Schleier  = grober Kontrast fern / nah (Dunst, Lichthöfe legen sich über die Ferne → < 1)
// Danach Flacker-Prüfung: Mittel/Hoch, stillstehende Kamera, 4 Bilder – Kanten dürfen sich nicht ändern (Filmkorn vor SMAA ließ sie flackern).
//   node crate/tools/sharp-shots.mjs [ausgabeordner] [--dpr=1|2] [--only=shot,shot] [--q=low,mid,high] [--reuse] [--vars='{"tag":["mid",{"rays":false,"_eval":"…"}]}']
//   → <ordner>/<blick>-<stufe>.png + Tabelle; SHARP OK, wenn überall Schärfe fern ≥ 0,85, Schleier ≥ 0,65 und Flackern ≤ 300 Pixel (je Pixelverhältnis²)
import http from 'http'; import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const arg = k => (process.argv.find(a => a.startsWith(`--${k}=`)) || '').slice(k.length + 3);
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-sharp'); fs.mkdirSync(out, { recursive: true });
const dpr = +(arg('dpr') || 1), only = arg('only').split(',').filter(Boolean), Q = (arg('q') || 'low,mid,high').split(',');
const VW = dpr === 2 ? 1440 : 1920, VH = dpr === 2 ? 900 : 1080;
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary', '.png': 'image/png', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const REUSE = process.argv.includes('--reuse');   // nur neu auswerten (Bilder + rows.json aus dem letzten Lauf)
let errs = 0, browser = null; const flick = [];
const rows = REUSE ? JSON.parse(fs.readFileSync(path.join(out, 'rows.json'), 'utf8')) : await shoot();
async function shoot() {
browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: VW, height: VH }, deviceScaleFactor: dpr })).newPage();
page.on('pageerror', e => { errs++; console.log('  PAGE ERROR: ' + e.message); });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { const A = __cc; A.settings.intro = false; A.newGame(); A.ui.play(); A.pause(false); delete A.settings.intro; document.getElementById('ui').style.visibility = 'hidden';
  A.eco.S.money = 1e6; A.eco.S.xp = 1e6;
  window.__cam = (eye, at) => { A.player.enabled = false; A.player.sync = () => {}; const c = A.camera; c.position.set(...eye); c.lookAt(...at); c.updateMatrixWorld(); }; });
await W(1500);
// volle Halle: Ware bestellen und einräumen lassen (Regale mit Bildschildern)
await E(async () => {
  const A = __cc; A.acceptOffer(A.eco.offers()[0].id);
  A.order({ 'k:kestrel': 2, 'w:vexp9': 3, 'a:a9': 6, 'a:a762': 3, 'm:reddot': 3, 'w:falcon': 2, 'w:brute': 2, 'm:supp_r': 2, 'a:a12': 6 });
  for (let i = 0; i < 300; i++) A.eco.update(.05).forEach(ev => ev.type === 'delivery' && A.stations.queueDelivery(ev.order));
  A.light.setTime(.5);
});
await W(2500);
// Entfernung je Kachel (Strahl gegen die Szene), Raster 24 × 14
const depthGrid = () => E(async () => {
  const THREE = await import('three'), A = __cc, rc = new THREE.Raycaster(), nx = 24, ny = 14, d = [];
  rc.layers.enableAll();
  const objs = []; A.scene.traverse(o => { if (o.isMesh && o.visible && !o.userData.noAO) objs.push(o); });
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    rc.setFromCamera(new THREE.Vector2((i + .5) / nx * 2 - 1, 1 - (j + .5) / ny * 2), A.camera);
    const h = rc.intersectObjects(objs, false).find(h => h.object.visible); d.push(h ? +h.distance.toFixed(2) : 999);
  }
  return { nx, ny, d };
});
const SHOTS = [
  ['hall', [-13, 1.7, -8.4], [0, 2.2, 4]],           // quer durch die Halle (Regale, Tore, Werkbänke)
  ['docks', [-2, 1.8, -3.5], [16, 1.4, 1.5]],        // zu den Toren und in den Hof
  ['long', [-14, 1.75, 9], [14, 1.5, -6]],           // diagonal über die ganze Halle
  ['high', [-14, 5.8, -9.5], [2, 1, 3]],             // von oben über die Halle
  ['yard', [33, 2.2, -9], [16, 2.4, 2]],             // Hof → Halle
].filter(s => !only.length || only.includes(s[0]));
const setQ = (q, extra = {}) => E(([q, extra]) => { const A = __cc; Object.assign(A.settings, { quality: q, autoRes: false }, extra); delete A.settings._eval; A.autoRes = A._autoRes || (A._autoRes = A.autoRes); A.applySettings(); }, [q, extra]);
const rows = [];
for (const [name, eye, at] of SHOTS) {
  await E(([e, a]) => __cam(e, a), [eye, at]);
  await setQ('high'); await W(400);
  const grid = await depthGrid(); fs.writeFileSync(path.join(out, `${name}-depth.json`), JSON.stringify(grid));
  const extra = arg('vars') ? Object.entries(JSON.parse(arg('vars'))).map(([t, [q, o]]) => [t, q, o]) : [];   // --vars='{"mid-norays":["mid",{"rays":false}]}'
  const variants = [...Q.map(q => [q, q, {}]), ...extra, ['ref', 'low', {}]];
  for (const [tag, q, o] of variants) {
    await E(() => { for (const k of ['rays', 'haze', 'post', 'aa', 'gi', 'decals', 'floorRefl', 'weather']) delete __cc.settings[k]; });
    await setQ(q, o);
    if (o._eval) await E(s => eval(s), o._eval);   // nur für Versuche: z. B. "__cc.post.bloom.enabled = false"

    // Referenz: wie Niedrig (ohne Nachbearbeitung, MSAA), aber doppelt so fein gerendert; der Browser verkleinert beim Anzeigen
    if (tag === 'ref') await E(d => { __cc.autoRes = () => {}; __cc.renderer.setPixelRatio(d * 2); __cc.renderer.setSize(innerWidth, innerHeight); }, dpr);
    await W(1500);
    const pr = await E(() => __cc.renderer.getPixelRatio());
    const f = path.join(out, `${name}-${tag}.png`); await page.screenshot({ path: f });
    rows.push({ name, tag, pr, f }); if (tag === 'ref') console.log(`  ${name}: Referenz Pixelverhältnis ${pr}`);
  }
}
// Flacker-Prüfung: Halle quer, Effekte mit eigener Bewegung (Strahlen, Dunst) aus, 4 Bilder hintereinander, untere rechte Ecke (Zaun, ohne Rundumleuchte)
if (!only.length || only.includes('hall')) for (const q of ['mid', 'high']) {
  await E(([e, a]) => __cam(e, a), [[-13, 1.7, -8.4], [0, 2.2, 4]]);
  await E(() => { for (const k of ['rays', 'haze', 'post', 'aa', 'gi', 'decals', 'floorRefl', 'weather']) delete __cc.settings[k]; });
  await setQ(q, { rays: false, haze: false }); await W(1500);
  const f = []; for (let i = 0; i < 4; i++) { f.push(path.join(out, `flicker-${q}-${i}.png`)); await page.screenshot({ path: f[i] }); await W(150); }
  flick.push([q, f]);
}
return rows;
}
// Auswertung (Python/numpy): Gradientenenergie je Kachel, Stufe / Referenz, gemittelt nach Entfernung
const py = `
import json,sys,numpy as np
from PIL import Image
rows=json.loads(sys.argv[1]); out=sys.argv[2]; res={}
def box(a,r):
  c=np.cumsum(np.cumsum(np.pad(a,((r+1,r),(r+1,r)),mode='edge'),0),1); n=2*r+1
  return (c[n:,n:]-c[:-n,n:]-c[n:,:-n]+c[:-n,:-n])/(n*n)
def L(f):
  a=np.asarray(Image.open(f).convert('L'),dtype=np.float32)/255.
  s1=box(a,1); s3=box(box(a,2),2); s8=box(box(a,5),5)
  return s1-s3, s3-s8   # feines Band (1–2 px) und grobes Band (Kontrast im Großen)
for r in rows: res.setdefault(r['name'],{})[r['tag']]=r
tab=[]
for name,v in res.items():
  D=json.load(open(f"{out}/{name}-depth.json")); nx,ny,d=D['nx'],D['ny'],np.array(D['d']).reshape(D['ny'],D['nx'])
  R,RC=L(v['ref']['f']); H,Wd=R.shape
  for tag,r in v.items():
    if tag=='ref': continue
    G,GC=L(r['f']); acc={'near':[], 'mid':[], 'far':[]}; veil={'near':[], 'mid':[], 'far':[]}; noi={'near':[], 'mid':[], 'far':[]}
    for j in range(ny):
      for i in range(nx):
        y0,y1,x0,x1=j*H//ny,(j+1)*H//ny,i*Wd//nx,(i+1)*Wd//nx
        lr=R[y0:y1,x0:x1]; lg=G[y0:y1,x0:x1]; e=(lr*lr).sum()
        if e/lr.size<2e-5: continue   # Kachel ohne Feinheiten (glatte Wand)
        cr=RC[y0:y1,x0:x1]; ec=(cr*cr).sum()
        if ec<1e-9: continue
        kc=(GC[y0:y1,x0:x1]*cr).sum()/ec   # grober Kontrast gegenüber Referenz (Schleier, Farbkorrektur)
        if kc<.05: continue
        k=(lg*lr).sum()/e/kc   # Feinheiten je Grobkontrast: Unschärfe → < 1, Schleier/Helligkeit zählen nicht
        z='near' if d[j,i]<8 else 'mid' if d[j,i]<15 else 'far'
        acc[z].append(k); veil[z].append(kc); noi[z].append(((lg/kc-k*lr)**2).sum()/e)   # Fremdes (Rauschen, Treppen, Splitter) je Referenz-Feinheit
    tab.append([name,tag,r['pr']]+[float(np.median(acc[z])) if acc[z] else None for z in ('near','mid','far')]+[float(np.median(noi['far'])) if noi['far'] else None, float(np.median(veil['far']) / np.median(veil['near'])) if veil['far'] and veil['near'] else None, len(acc['far'])])
print(json.dumps(tab))
`;
if (!REUSE) fs.writeFileSync(path.join(out, 'rows.json'), JSON.stringify(rows));
const tab = JSON.parse(execFileSync('python3', ['-c', py, JSON.stringify(rows), out]).toString());
console.log(`\nSchärfe gegenüber Referenz (1,0 = so scharf wie doppelt fein gerendert), Fenster ${VW}×${VH} @${dpr}x`);
console.log('Blick      Stufe    Pixelv. Schärfe: nah  mittel fern   Störung fern  Schleier fern (Kontrast fern/nah) (Kacheln fern)');
let bad = 0;
for (const [n, t, pr, a, b, c, z, kc, nf] of tab) {
  const f = x => x == null ? '  –  ' : x.toFixed(2).padStart(5);
  const flag = (c != null && c < .85) || (kc != null && kc < .65) ? '  ⚠' : ''; if (flag) bad++;
  console.log(`${n.padEnd(10)} ${t.padEnd(8)} ${String(pr).padEnd(7)}       ${f(a)}  ${f(b)}  ${f(c)}   ${f(z)}         ${f(kc)}        ${nf}${flag}`);
}
for (const [q, f] of flick) {
  const n = +execFileSync('python3', ['-c', `
import sys,numpy as np
from PIL import Image
a=[np.asarray(Image.open(f).convert('RGB')).astype(int) for f in sys.argv[1:]]
H,W=a[0].shape[:2]; a=[x[H//2:,W*3//4:] for x in a]
print(sum(int((np.abs(a[i]-a[i+1]).max(2)>30).sum()) for i in range(len(a)-1)))`, ...f]).toString();
  const flag = n > 300 * dpr * dpr ? '  ⚠' : ''; if (flag) bad++;
  console.log(`Flackern ${q}: ${n} Pixel ändern sich zwischen Bildern bei stillstehender Kamera${flag}`);
}
console.log(`Bilder: ${out}`);
await browser?.close(); srv.close();
if (errs) { console.log(`SHARP FEHLER (${errs} Seitenfehler)`); process.exit(1); }
console.log(bad ? `SHARP FEHLER (${bad}× Ferne zu weich oder verrauscht)` : 'SHARP OK');
process.exit(bad ? 1 : 0);
