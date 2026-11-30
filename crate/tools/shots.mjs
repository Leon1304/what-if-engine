// Bildprüfung der 3D-Szene (ohne Oberfläche): Schacht-Haufen, Werkbank, Kiste, Regal, Lkw, Hand, Halle.
//   node crate/tools/shots.mjs [ausgabeordner] [--only name,name]
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const out = path.resolve(process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'work/crate-shots'); fs.mkdirSync(out, { recursive: true });
const only = (process.argv.find(a => a.startsWith('--only=')) || '').slice(7).split(',').filter(Boolean);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); const p = fs.existsSync(f) && fs.statSync(f).isDirectory() ? path.join(f, 'index.html') : f;
  if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); }).listen(0);
const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] });
const page = await (await browser.newContext({ viewport: { width: 1280, height: 720 } })).newPage();
page.on('pageerror', e => console.log('  PAGE ERROR: ' + e.message + '\n' + (e.stack || '').split('\n').slice(0, 4).join('\n')));
page.on('console', m => { if (m.type() === 'error' && !/404|fonts/.test(m.text())) console.log('  console: ' + m.text()); });
const E = (f, a) => page.evaluate(f, a), W = ms => page.waitForTimeout(ms);
await page.goto(`http://localhost:${srv.address().port}/index.html`);
await page.waitForFunction(() => window.__cc?.ui?.mode === 'menu', null, { timeout: 120000 });
await E(() => { __cc.newGame(); __cc.ui.play(); __cc.pause(false); const u = document.getElementById('ui'); u.style.visibility = 'hidden'; window.__cam = (eye, at) => { __cc.player.enabled = false; __cc.player.sync = () => {}; const c = __cc.camera; c.position.set(...eye); c.lookAt(...at); }; });
// Szene füllen: Auftrag, Lieferung, Montage, Kiste teilweise gepackt, Regal bestückt
await E(async () => {
  const A = __cc; A.acceptOffer(A.eco.offers()[0].id);
  A.eco.S.money = 50000; A.eco.S.xp = 99999;
  A.order({ 'k:kestrel': 2, 'w:vexp9': 3, 'a:a9': 6, 'a:a762': 3, 'm:reddot': 3, 'w:falcon': 2, 'w:brute': 2, 'm:supp_r': 2, 'k:hornet': 1, 'a:a12': 6 });
  for (let i = 0; i < 300; i++) A.eco.update(.05).forEach(ev => ev.type === 'delivery' && A.stations.queueDelivery(ev.order));
  A.stations.releaseChute();
});
await W(6500);
const shot = async (name, eye, at, wait = 400) => { if (only.length && !only.includes(name)) return; await E(([e, a]) => __cam(e, a), [eye, at]); await W(wait); await page.screenshot({ path: path.join(out, name + '.png') }); console.log('📷 ' + path.join(out, name + '.png')); };
const spot = n => E(n => { const s = __cc.world.spots[n]; return s ? s.p.toArray() : null; }, n);
const pad = await spot('spot_pad'), bench = await E(() => __cc.world.markWorld(__cc.stations.benches[0].st, 'm_vise').p.toArray());
const front = (obj, d, h, side = 0) => E(([obj, d, h, side]) => { const o = obj === 'bench' ? __cc.stations.benches[0].st.obj : obj === 'case' ? __cc.cases.all()[0].obj : obj === 'truck' ? __cc.stations.trucks[0].obj : __cc.stations.racks[0].obj;
  const f = new o.position.constructor(side, 0, 1).applyQuaternion(o.getWorldQuaternion(new o.quaternion.constructor())); const p = o.getWorldPosition(new o.position.constructor());
  return [[p.x + f.x * d, h, p.z + f.z * d], [p.x, obj === 'truck' ? 1.2 : obj === 'rack' ? 1 : .8, p.z]]; }, [obj, d, h, side]);
await shot('pile', [pad[0] + 3.2, 2.2, pad[2] + 2.6], [pad[0], .3, pad[2]]);
await E(async () => { const S = __cc.stations, b = S.benches[0]; S.startKit(b, 'falcon'); for (let i = 0; i < 6; i++) { S.stepKit(b); await new Promise(r => setTimeout(r, 420)); }
  const m = __cc.items.create('m:reddot'); S.attachMod(b, m); const s = __cc.items.create('m:supp_r'); S.attachMod(b, s); });
{ const [e] = await front('bench', 1.1, bench[1] + .6, .25); await shot('bench', e, bench); }
// Kiste: Ware hineinlegen und einräumen
const casePos = await E(async () => { const C = __cc.cases.all()[0]; const I = __cc.cases.inner(C);
  const keys = ['w:vexp9', 'w:vexp9', 'a:a9', 'a:a9', 'a:a9', 'a:a762', 'a:a762'];
  for (const k of keys) { const it = __cc.items.create(k); __cc.items.free(it, I.c.clone().add({ x: (Math.random() - .5) * .6, y: .4, z: (Math.random() - .5) * .3 }), it.pose.q); }
  await new Promise(r => setTimeout(r, 1500)); return C.obj.position.toArray(); });
{ const [e, a] = await front('case', 1.3, 2.0, .3); await shot('case-messy', e, a); }
await E(() => __cc.cases.tidy(__cc.cases.all()[0])); await W(800);
{ const [e, a] = await front('case', 1.3, 2.0, .3); await shot('case-tidy', e, a); }
// Regal: Ware auf die Böden legen
const rack = await E(async () => { const st = __cc.stations.racks[0]; const out = [];
  for (const [n, m] of Object.entries(st.marks)) { if (!n.startsWith('slot_')) continue; const w = __cc.world.markWorld(st, n); out.push(w.p.toArray()); }
  const keys = ['w:falcon', 'a:a762', 'w:brute', 'a:a12', 'm:reddot', 'w:vexp9', 'a:a9', 'k:kestrel', 'a:a556'];
  out.slice(0, 9).forEach((p, i) => { for (let j = 0; j < 5; j++) { const it = __cc.items.create(keys[i % keys.length]); __cc.items.free(it, { x: p[0] + (j - 2) * .16, y: p[1] + .3 + j * .05, z: p[2] }, it.pose.q); } });
  await new Promise(r => setTimeout(r, 2500)); return __cc.stations.racks[0].obj.position.toArray(); });
{ const [e, a] = await front('rack', 3.4, 1.7, .4); await shot('rack', e, a); }
const bay = await spot('spot_bay_1');
{ const [e, a] = await front('truck', 7, 3.2, -.8); await shot('truck', e, a, 600); }
const sp = await spot('spot_spawn');
await shot('hall', [sp[0], 1.65, sp[2]], [sp[0] + 6, 1.4, sp[2] - 8]);
await shot('hall2', [0, 5.5, 9], [0, 0, -4]);
const safe = await spot('spot_safe');
await shot('safe', [safe[0] + 1.8, 1.5, safe[2] + .4], [safe[0], .8, safe[2]], 1500);
// Hand
await E(() => { __cc.player.enabled = true; delete __cc.player.sync; const its = __cc.items.byState('free').filter(i => i.key === 'w:falcon').slice(0, 1); for (const it of its) __cc.interact.take(it); __cc.player.spawn(new __cc.camera.position.constructor(0, 0, 4), 0); });
await shot('hand', [0, 1.62, 4], [0, 1.5, 0]);
await browser.close(); srv.close();
