const fs = require('fs');
const path = require('path');
const http = require('http');
const net = require('net');
const { execSync, spawn } = require('child_process');
const puppeteer = require('puppeteer-core');

const ROOT_DIR = path.resolve(__dirname, '../..');
const SERVER_DIR = path.join(ROOT_DIR, 'server');
const STATIC_DIR = path.join(SERVER_DIR, 'static');
const AXE_PATH = require.resolve('axe-core/axe.min.js');
const AXE_SRC = fs.readFileSync(AXE_PATH, 'utf8');

const CLEAN_ROUTES = [
  '/',
  '/services/',
  '/sourcing-blueprint/',
  '/how-we-work/',
  '/sample-blueprint/',
  '/sample-blueprint/document/',
  '/independence/',
  '/contact/',
  '/who-we-serve/',
  '/stages/delivery-and-installation/',
  '/insights/',
  '/insights/the-60-km-question/',
  '/about/',
  '/quick-fit-check/',
  '/diagnostic-intake/',
  '/booking-confirmation/',
  '/privacy/',
  '/styleguide/',
  '/newsletter/confirmed/',
  '/newsletter/unsubscribed/'
];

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

function findPython() {
  const candidates = [
    path.join(ROOT_DIR, '.venv', 'Scripts', 'python.exe'),
    path.join(ROOT_DIR, '.venv', 'bin', 'python'),
    'python',
    'py'
  ];
  for (const c of candidates) {
    if (c === 'python' || c === 'py' || fs.existsSync(c)) {
      return c;
    }
  }
  return 'python';
}

function getFreePort() {
  return new Promise((resolve, reject) => {
    const srv = net.createServer();
    srv.unref();
    srv.on('error', reject);
    srv.listen(0, '127.0.0.1', () => {
      const { port } = srv.address();
      srv.close(() => resolve(port));
    });
  });
}

function httpGetStatus(url) {
  return new Promise((resolve) => {
    http.get(url, (res) => {
      res.resume();
      resolve(res.statusCode);
    }).on('error', () => resolve(0));
  });
}

async function waitForServer(url, proc, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    if (proc.exitCode !== null) {
      throw new Error(`Django server exited early with code ${proc.exitCode}`);
    }
    const st = await httpGetStatus(url);
    if (st === 200) return;
    await new Promise(r => setTimeout(r, 200));
  }
  throw new Error(`Timed out waiting for Django server at ${url}`);
}

async function run() {
  const port = await getFreePort();
  const baseUrl = `http://127.0.0.1:${port}`;
  const python = findPython();

  const djangoProc = spawn(
    python,
    [path.join(SERVER_DIR, 'manage.py'), 'runserver', `127.0.0.1:${port}`, '--noreload'],
    {
      cwd: ROOT_DIR,
      env: { ...process.env, SITE_URL: baseUrl, PYTHONDONTWRITEBYTECODE: '1' },
      stdio: ['ignore', 'pipe', 'pipe']
    }
  );

  let serverLogs = '';
  djangoProc.stdout.on('data', d => { serverLogs += d.toString(); });
  djangoProc.stderr.on('data', d => { serverLogs += d.toString(); });

  const browser = await puppeteer.launch({
    executablePath: findChrome(),
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const summary = [];
  let hasFailure = false;

  try {
    await waitForServer(`${baseUrl}/`, djangoProc);
    const page = await browser.newPage();

    // 1. Link & asset crawl + document.fonts
    let brokenRefs = 0;
    let non200Pages = 0;
    let fontsLoaded = true;
    const checkedAssets = new Set();

    for (const route of CLEAN_ROUTES) {
      const resp = await page.goto(`${baseUrl}${route}`, { waitUntil: 'load' });
      if (!resp || resp.status() !== 200) {
        non200Pages++;
      }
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
        const abs = r.startsWith('/') ? r : `/${r}`;
        const st = await httpGetStatus(`${baseUrl}${abs}`);
        if (st !== 200) {
          brokenRefs++;
          console.error(`Broken reference on ${route}: ${r} (HTTP ${st})`);
        }
      }
    }

    // Check CSS url() references
    const cssDir = path.join(STATIC_DIR, 'css');
    for (const cf of fs.readdirSync(cssDir).filter(x => x.endsWith('.css'))) {
      const cssTxt = fs.readFileSync(path.join(cssDir, cf), 'utf8');
      const urls = cssTxt.matchAll(/url\(['"]?([^'")]+)['"]?\)/g);
      for (const m of urls) {
        const u = m[1];
        if (u.startsWith('data:') || u.startsWith('http')) continue;
        const resolved = path.posix.normalize('/static/css/' + u);
        const st = await httpGetStatus(`${baseUrl}${resolved}`);
        if (st !== 200) {
          brokenRefs++;
          console.error(`Broken CSS url() in ${cf}: ${u} -> ${resolved} (HTTP ${st})`);
        }
      }
    }

    const crawlOk = non200Pages === 0 && brokenRefs === 0 && fontsLoaded;
    if (!crawlOk) hasFailure = true;
    summary.push({ check: '1. Link & asset crawl', status: crawlOk ? 'PASS' : 'FAIL', detail: `pages=${CLEAN_ROUTES.length}, non200=${non200Pages}, broken=${brokenRefs}, fonts=${fontsLoaded}` });

    // 2. Horizontal overflow at 1440, 1024, 768, 390
    let overflowFailures = 0;
    for (const route of CLEAN_ROUTES) {
      for (const w of [1440, 1024, 768, 390]) {
        await page.setViewport({ width: w, height: 800 });
        await page.goto(`${baseUrl}${route}`, { waitUntil: 'load' });
        const ov = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
        if (ov) {
          overflowFailures++;
          console.error(`Overflow: ${route} at ${w}px`);
        }
      }
    }
    if (overflowFailures > 0) hasFailure = true;
    summary.push({ check: '2. Horizontal overflow', status: overflowFailures === 0 ? 'PASS' : 'FAIL', detail: `${CLEAN_ROUTES.length} pages x 4 widths, failures=${overflowFailures}` });

    // 3. Document geometry (12 pages at 794x1123)
    await page.setViewport({ width: 1200, height: 1200 });
    await page.goto(`${baseUrl}/sample-blueprint/document/`, { waitUntil: 'load' });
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
    for (const route of CLEAN_ROUTES) {
      await page.goto(`${baseUrl}${route}`, { waitUntil: 'load' });
      await page.evaluate(AXE_SRC);
      const res = await page.evaluate(async () => await window.axe.run());
      if (res.violations.length > 0) {
        axeViolations += res.violations.length;
        console.error(`Axe violations on ${route}:`, res.violations.map(v => v.id));
      }
    }
    if (axeViolations > 0) hasFailure = true;
    summary.push({ check: '4. Axe accessibility', status: axeViolations === 0 ? 'PASS' : 'FAIL', detail: `${CLEAN_ROUTES.length} pages, violations=${axeViolations}` });

    // 5. Canonical copy audit against live Django server
    let copyOk = false;
    let copyDetail = '';
    try {
      const out = execSync(`"${python}" tools/audit_copy.py --base-url ${baseUrl}`, { cwd: ROOT_DIR, encoding: 'utf8' });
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
      const out = execSync(`"${python}" tools/check-em-dash.py`, { cwd: ROOT_DIR, encoding: 'utf8' });
      dashOk = true;
      dashDetail = out.trim();
    } catch (e) {
      dashDetail = (e.stdout || e.message).toString().trim();
    }
    if (!dashOk) hasFailure = true;
    summary.push({ check: '6. Em dash scan', status: dashOk ? 'PASS' : 'FAIL', detail: dashDetail });

    // 7. Quick fit check E2E (success path, 403/500 resilience, missing question validation)
    const fitRes = await runQuickFitCheckE2E(browser, baseUrl);
    if (!fitRes.ok) hasFailure = true;
    summary.push({ check: '7. Quick fit check E2E', status: fitRes.ok ? 'PASS' : 'FAIL', detail: fitRes.detail });

    console.table(summary);
  } finally {
    await browser.close();
    if (djangoProc.exitCode === null) {
      djangoProc.kill('SIGTERM');
    }
  }

  process.exit(hasFailure ? 1 : 0);
}

async function runQuickFitCheckE2E(browser, baseUrl) {
  const details = [];
  let ok = true;
  const e2ePage = await browser.newPage();
  const pageErrors = [];
  e2ePage.on('pageerror', err => pageErrors.push(err.message));

  async function waitForPanelVisibleBelowHeader() {
    await e2ePage.waitForFunction(() => {
      const header = document.getElementById('header-mount');
      const panel = document.getElementById('result-panel');
      if (!header || !panel) return false;
      const hRect = header.getBoundingClientRect();
      const pRect = panel.getBoundingClientRect();
      return pRect.top >= hRect.bottom - 1 && pRect.top <= window.innerHeight - 100;
    }, { timeout: 5000 });
  }

  try {
    await e2ePage.setViewport({ width: 1440, height: 900 });

    // A) Real 201 success flow
    await e2ePage.goto(`${baseUrl}/quick-fit-check/`, { waitUntil: 'networkidle0' });
    await e2ePage.click('input[name="q1"][value="Residential furniture"]');
    await e2ePage.click('input[name="q2"][value="31 to 80"]');
    await e2ePage.click('input[name="q3"][value="Reducing cost"]');
    await e2ePage.click('input[name="q4"][value="In 3 to 12 months"]');
    await e2ePage.click('input[name="q5"][value="Rough figures"]');
    await e2ePage.click('input[name="q6"][value="No, I want to decide myself"]');
    await e2ePage.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    const [postResp] = await Promise.all([
      e2ePage.waitForResponse(
        res => res.request().method() === 'POST' && res.url().includes('/api/v1/fit-checks/'),
        { timeout: 5000 }
      ),
      e2ePage.click('#fit-check-form button[type="submit"]')
    ]);
    const postStatus = postResp.status();
    await waitForPanelVisibleBelowHeader();

    const succState = await e2ePage.evaluate(() => ({
      statusText: document.getElementById('result-status')?.innerText.trim(),
      activeId: document.activeElement ? document.activeElement.id : null,
      btnDisabled: document.querySelector('#fit-check-form button[type="submit"]').disabled
    }));
    if (postStatus !== 201 || succState.statusText !== 'A good fit' || succState.activeId !== 'result-heading' || succState.btnDisabled) {
      ok = false;
      details.push(`success_fail(${postStatus},${succState.statusText},${succState.activeId})`);
    } else {
      details.push('201=PASS');
    }

    // B) Forced 403 and 500 resilience via interception
    await e2ePage.setRequestInterception(true);
    let forcedStatus = 403;
    e2ePage.on('request', (req) => {
      if (req.method() === 'POST' && req.url().includes('/fit-checks/')) {
        req.respond({ status: forcedStatus, contentType: 'application/json', body: JSON.stringify({ error: 'FORCED' }) });
      } else {
        req.continue();
      }
    });

    for (const [code, q1Val, expectedStatus] of [
      [403, 'Residential furniture', 'A good fit'],
      [500, 'Something else', 'Probably not the right fit']
    ]) {
      forcedStatus = code;
      await e2ePage.goto(`${baseUrl}/quick-fit-check/`, { waitUntil: 'networkidle0' });
      if (code === 500) {
        await e2ePage.evaluate(() => { delete window.SW_CONFIG; });
      }
      await e2ePage.click(`input[name="q1"][value="${q1Val}"]`);
      await e2ePage.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
      await e2ePage.click('#fit-check-form button[type="submit"]');
      await waitForPanelVisibleBelowHeader();
      const st = await e2ePage.evaluate(() => ({
        statusText: document.getElementById('result-status')?.innerText.trim(),
        activeId: document.activeElement ? document.activeElement.id : null,
        btnDisabled: document.querySelector('#fit-check-form button[type="submit"]').disabled
      }));
      if (st.statusText !== expectedStatus || st.activeId !== 'result-heading' || st.btnDisabled) {
        ok = false;
        details.push(`${code}_fail(${st.statusText},${st.activeId})`);
      } else {
        details.push(`${code}=PASS`);
      }
    }

    // C) Unanswered question banner & scroll to first missing question
    await e2ePage.goto(`${baseUrl}/quick-fit-check/`, { waitUntil: 'networkidle0' });
    await e2ePage.evaluate(() => {
      document.querySelectorAll('input[name="q2"], input[name="q5"]').forEach(r => { r.checked = false; });
      window.scrollTo(0, document.body.scrollHeight);
    });
    await e2ePage.click('#fit-check-form button[type="submit"]');
    await e2ePage.waitForFunction(() => {
      const q2 = document.querySelector('input[name="q2"]');
      const h = document.getElementById('header-mount');
      if (!q2 || !h) return false;
      const g = q2.closest('.form-group');
      return g && g.getBoundingClientRect().top >= h.getBoundingClientRect().bottom - 1 && g.getBoundingClientRect().top <= window.innerHeight - 50;
    }, { timeout: 5000 });
    const unans = await e2ePage.evaluate(() => ({
      err: document.querySelector('.form-error-banner')?.innerText.trim() || '',
      btnDisabled: document.querySelector('#fit-check-form button[type="submit"]').disabled
    }));
    if (!unans.err.includes('Question 2') || !unans.err.includes('Question 5') || unans.btnDisabled) {
      ok = false;
      details.push('missing_validation_fail');
    } else {
      details.push('validation=PASS');
    }

    if (pageErrors.length > 0) {
      ok = false;
      details.push(`pageErrors=${pageErrors.length}`);
    }
  } catch (err) {
    ok = false;
    details.push(err.message);
  } finally {
    await e2ePage.close();
  }
  return { ok, detail: details.join(', ') };
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
