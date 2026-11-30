const fs = require('fs');
const path = require('path');
const http = require('http');
const { execSync } = require('child_process');
const puppeteer = require('puppeteer-core');
const { startServer } = require('../serve');

const ROOT_DIR = path.resolve(__dirname, '../..');
const WEB_DIR = path.join(ROOT_DIR, 'web');
const AXE_PATH = require.resolve('axe-core/axe.min.js');
const AXE_SRC = fs.readFileSync(AXE_PATH, 'utf8');

function findChrome() {
  if (process.env.CHROME_PATH && fs.existsSync(process.env.CHROME_PATH)) {
    return process.env.CHROME_PATH;
  }
  const candidates = [
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
    'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
  ];
  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  throw new Error('Chrome/Edge executable not found. Set CHROME_PATH.');
}

function httpGetStatus(url) {
  return new Promise((resolve) => {
    http.get(url, (res) => {
      res.resume();
      resolve(res.statusCode);
    }).on('error', () => resolve(0));
  });
}

async function run() {
  const port = 8099;
  const baseUrl = `http://127.0.0.1:${port}`;
  const server = await startServer(port);
  const browser = await puppeteer.launch({
    executablePath: findChrome(),
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const htmlPages = fs.readdirSync(WEB_DIR).filter(f => f.endsWith('.html')).sort();
  const activePages = htmlPages.filter(f => f !== 'sample-blueprint-delivery.html' && f !== '404.html');

  const summary = [];
  let hasFailure = false;

  try {
    const page = await browser.newPage();

    // 1. Link & asset crawl + document.fonts
    let brokenRefs = 0;
    let non200Pages = 0;
    let fontsLoaded = true;
    const checkedAssets = new Set();

    for (const f of htmlPages) {
      const resp = await page.goto(`${baseUrl}/${f}`, { waitUntil: 'load' });
      if (!resp || resp.status() !== 200) {
        non200Pages++;
      }
      if (f === 'sample-blueprint-delivery.html') continue;
      await page.evaluate(() => document.fonts.ready);
      const fontStatus = await page.evaluate(() => document.fonts.size > 0);
      if (!fontStatus) fontsLoaded = false;

      const refs = await page.evaluate(() => {
        const list = [];
        document.querySelectorAll('a[href], link[href]').forEach(el => {
          const href = el.getAttribute('href');
          if (href && !href.startsWith('#') && !href.startsWith('http') && !href.startsWith('mailto:') && !href.startsWith('tel:')) {
            list.push(href.split('#')[0]);
          }
        });
        document.querySelectorAll('script[src], iframe[src], img[src]').forEach(el => {
          const src = el.getAttribute('src');
          if (src && !src.startsWith('http') && !src.startsWith('data:')) {
            list.push(src.split('#')[0]);
          }
        });
        return list;
      });

      for (const r of refs) {
        if (!r || checkedAssets.has(r)) continue;
        checkedAssets.add(r);
        const st = await httpGetStatus(`${baseUrl}/${r.replace(/^\/+/, '')}`);
        if (st !== 200) {
          brokenRefs++;
          console.error(`Broken reference on ${f}: ${r} (HTTP ${st})`);
        }
      }
    }

    // Check CSS url() references
    const cssDir = path.join(WEB_DIR, 'assets/css');
    for (const cf of fs.readdirSync(cssDir).filter(x => x.endsWith('.css'))) {
      const cssTxt = fs.readFileSync(path.join(cssDir, cf), 'utf8');
      const urls = cssTxt.matchAll(/url\(['"]?([^'")]+)['"]?\)/g);
      for (const m of urls) {
        const u = m[1];
        if (u.startsWith('data:') || u.startsWith('http')) continue;
        const resolved = path.posix.normalize('/assets/css/' + u);
        const st = await httpGetStatus(`${baseUrl}${resolved}`);
        if (st !== 200) {
          brokenRefs++;
          console.error(`Broken CSS url() in ${cf}: ${u} -> ${resolved} (HTTP ${st})`);
        }
      }
    }

    const crawlOk = non200Pages === 0 && brokenRefs === 0 && fontsLoaded;
    if (!crawlOk) hasFailure = true;
    summary.push({ check: '1. Link & asset crawl', status: crawlOk ? 'PASS' : 'FAIL', detail: `pages=${htmlPages.length}, non200=${non200Pages}, broken=${brokenRefs}, fonts=${fontsLoaded}` });

    // 2. Horizontal overflow at 1440, 1024, 768, 390
    let overflowFailures = 0;
    for (const f of activePages) {
      for (const w of [1440, 1024, 768, 390]) {
        await page.setViewport({ width: w, height: 800 });
        await page.goto(`${baseUrl}/${f}`, { waitUntil: 'load' });
        const ov = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
        if (ov) {
          overflowFailures++;
          console.error(`Overflow: ${f} at ${w}px`);
        }
      }
    }
    if (overflowFailures > 0) hasFailure = true;
    summary.push({ check: '2. Horizontal overflow', status: overflowFailures === 0 ? 'PASS' : 'FAIL', detail: `${activePages.length} pages x 4 widths, failures=${overflowFailures}` });

    // 3. Document geometry (12 pages at 794x1123)
    await page.setViewport({ width: 1200, height: 1200 });
    await page.goto(`${baseUrl}/sample-blueprint-document.html`, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    const docMetrics = await page.evaluate(() => {
      return Array.from(document.querySelectorAll('.doc-page')).map((p, idx) => {
        const footer = p.querySelector('.doc-running-footer');
        const content = p.querySelector('.doc-content');
        const fRect = footer ? footer.getBoundingClientRect() : null;
        let lastBottom = 0;
        if (content) {
          for (const ch of Array.from(content.children)) {
            const r = ch.getBoundingClientRect();
            if (r.bottom > lastBottom) lastBottom = r.bottom;
          }
        }
        const gap = fRect ? Math.round(fRect.top - lastBottom) : 0;
        const clips = p.scrollWidth > p.clientWidth || p.scrollHeight > p.clientHeight;
        return { page: idx + 1, w: p.clientWidth, h: p.clientHeight, clips, gap };
      });
    });
    const docBad = docMetrics.filter(d => d.clips || d.gap < 12 || d.w !== 794 || d.h !== 1123);
    const docOk = docMetrics.length === 12 && docBad.length === 0;
    if (!docOk) hasFailure = true;
    summary.push({ check: '3. Document geometry', status: docOk ? 'PASS' : 'FAIL', detail: `pages=${docMetrics.length}, invalid=${docBad.length}` });

    // 4. Axe-core accessibility audit
    await page.setViewport({ width: 1440, height: 900 });
    let axeViolations = 0;
    for (const f of activePages) {
      await page.goto(`${baseUrl}/${f}`, { waitUntil: 'load' });
      await page.evaluate(AXE_SRC);
      const res = await page.evaluate(async () => await window.axe.run());
      if (res.violations.length > 0) {
        axeViolations += res.violations.length;
        console.error(`Axe violations on ${f}:`, res.violations.map(v => v.id));
      }
    }
    if (axeViolations > 0) hasFailure = true;
    summary.push({ check: '4. Axe accessibility', status: axeViolations === 0 ? 'PASS' : 'FAIL', detail: `${activePages.length} pages, violations=${axeViolations}` });

    // 5. Canonical copy audit
    let copyOk = false;
    let copyDetail = '';
    try {
      const out = execSync('python tools/audit_copy.py', { cwd: ROOT_DIR, encoding: 'utf8' });
      copyOk = out.includes('pages passed.');
      copyDetail = out.split('\n').find(l => l.includes('SUMMARY'))?.trim() || 'PASS';
    } catch (e) {
      copyDetail = 'FAIL';
    }
    if (!copyOk) hasFailure = true;
    summary.push({ check: '5. Canonical copy audit', status: copyOk ? 'PASS' : 'FAIL', detail: copyDetail });

    // 6. Em dash scan
    let dashOk = false;
    let dashDetail = '';
    try {
      const out = execSync('python tools/check-em-dash.py', { cwd: ROOT_DIR, encoding: 'utf8' });
      dashOk = true;
      dashDetail = out.trim();
    } catch (e) {
      dashDetail = (e.stdout || e.message).toString().trim();
    }
    if (!dashOk) hasFailure = true;
    summary.push({ check: '6. Em dash scan', status: dashOk ? 'PASS' : 'FAIL', detail: dashDetail });

    console.table(summary);
  } finally {
    await browser.close();
    server.close();
  }

  process.exit(hasFailure ? 1 : 0);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
