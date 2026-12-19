// Usage: node render.js <outDir> <frames: "0-899" | "15,100,450"> [samples] [scale]
// Serves this folder, opens index.html in Chromium (WebGL) and saves each frame as JPEG.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require('playwright');

const root = __dirname;
const [outDir, spec, samples = '8', scale = '1'] = process.argv.slice(2);
const frames = spec.includes('-') ? (([a, b]) => Array.from({ length: b - a + 1 }, (_, i) => a + i))(spec.split('-').map(Number)) : spec.split(',').map(Number);
fs.mkdirSync(outDir, { recursive: true });

const types = { '.html': 'text/html', '.js': 'text/javascript' };
const server = http.createServer((req, res) => {
  const p = path.join(root, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(root) || !fs.existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(res);
});

server.listen(0, async () => {
  const port = server.address().port;
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
  page.on('pageerror', e => console.error('PAGE ERROR', e.message));
  page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.error('console', m.text()); });
  await page.goto(`http://localhost:${port}/index.html?samples=${samples}&scale=${scale}`);
  await page.waitForFunction('window.ready === true', null, { timeout: 120000 });
  console.error('GPU:', await page.evaluate('window.glInfo()'));
  const t0 = Date.now();
  for (const f of frames) {
    const url = await page.evaluate(n => window.renderFrame(n), f);
    fs.writeFileSync(path.join(outDir, `f${String(f).padStart(4, '0')}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
    if (f % 30 === 0) console.error(`frame ${f} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
  console.error(`done ${frames.length} frames in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  await browser.close(); server.close();
});
