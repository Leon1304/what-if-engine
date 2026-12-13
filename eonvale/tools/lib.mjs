// Gemeinsames für die Browser-Prüfungen: kleiner Webserver + Chromium, Seitenfehler zählen
import http from 'http'; import fs from 'fs'; import path from 'path'; import { chromium } from 'playwright';
export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary' };
export async function setup(outArg) {
  const out = path.resolve(outArg || 'work/eonvale'); fs.mkdirSync(out, { recursive: true });
  const srv = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const browser = await chromium.launch({ args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }); const X = { fails: 0, url: `http://localhost:${srv.address().port}/`, browser, out };
  X.ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) X.fails++; }; X.W = ms => new Promise(r => setTimeout(r, ms));
  X.open = async (ctx, tag, query = '') => { const p = await ctx.newPage(); p.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g|status of 404/.test(m.text())) { console.log(`  [${tag}] ${m.text()}`); X.fails++; } }); p.on('pageerror', e => { console.log(`  [${tag}] SEITENFEHLER ${e.message}\n${(e.stack || '').split('\n').slice(0, 4).join('\n')}`); X.fails++; }); await p.goto(X.url + query); await p.waitForFunction(() => window.__ev?.scene && document.querySelector('#nm'), null, { timeout: 60000 }); return p; };
  X.shot = async (p, n) => { const f = path.join(out, n + '.png'); await p.screenshot({ path: f }); console.log('  📷 ' + f); };
  X.done = async name => { await browser.close(); srv.close(); console.log(X.fails ? `${name} FEHLER (${X.fails})` : `${name} OK`); process.exit(X.fails ? 1 : 0); }; return X;
}
