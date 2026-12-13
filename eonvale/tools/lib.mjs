// Gemeinsames für die Browser-Prüfungen: kleiner Webserver + Chromium oder WebKit, Seitenfehler zählen
import http from 'http'; import fs from 'fs'; import path from 'path'; import * as PW from 'playwright';
export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.glb': 'model/gltf-binary' };
export async function setup(outArg, engine = 'chromium') {
  const out = path.resolve(outArg || 'work/eonvale'); fs.mkdirSync(out, { recursive: true });
  const srv = http.createServer((q, r) => { let f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
  const browser = await PW[engine].launch(engine === 'chromium' ? { args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] } : {}); const X = { fails: 0, url: `http://localhost:${srv.address().port}/`, browser, out };
  X.ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) X.fails++; }; X.W = ms => new Promise(r => setTimeout(r, ms));
  // Tests bleiben lautlos: alles, was zum Lautsprecher geht, läuft über Lautstärke 0 (WebKit schaltet im Hintergrund nicht selbst stumm)
  const hush = () => { window.__hush = 0; const c = AudioNode.prototype.connect; AudioNode.prototype.connect = function (d, ...a) { if (!(d instanceof AudioDestinationNode)) return c.call(this, d, ...a); const g = d.context.createGain(); g.gain.value = 0; c.call(this, g); c.call(g, d); window.__hush++; return d; }; };
  X.open = async (ctx, tag, query = '') => { const p = await ctx.newPage(); await p.addInitScript(hush); p.on('console', m => { if (m.type() === 'error' && !/favicon|fonts\.g|status of 404/.test(m.text())) { console.log(`  [${tag}] ${m.text()}`); X.fails++; } }); p.on('pageerror', e => { console.log(`  [${tag}] SEITENFEHLER ${e.message}\n${(e.stack || '').split('\n').slice(0, 4).join('\n')}`); X.fails++; }); await p.goto(X.url + query); await p.waitForFunction(() => window.__ev?.scene && document.querySelector('#nm'), null, { timeout: 60000 }); return p; };
  X.shot = async (p, n) => { const f = path.join(out, n + '.png'); await p.screenshot({ path: f }); console.log('  📷 ' + f); };
  X.done = async name => { await browser.close(); srv.close(); console.log(X.fails ? `${name} FEHLER (${X.fails})` : `${name} OK`); process.exit(X.fails ? 1 : 0); }; return X;
}
