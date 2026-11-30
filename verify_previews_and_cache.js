const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');
const http = require('http');
const { execSync } = require('child_process');

const AXE_SRC = fs.readFileSync('qa/verification/node_modules/axe-core/axe.min.js', 'utf8');

const ALL_PAGES = [
  'index.html', 'services.html', 'sourcing-blueprint.html', 'how-we-work.html',
  'sample-blueprint.html', 'sample-blueprint-document.html', 'independence.html',
  'contact.html', 'who-we-serve.html', 'stage-delivery-installation.html',
  'insights.html', 'insight-article.html', 'about.html', 'quick-fit-check.html',
  'diagnostic-intake.html', 'booking-confirmation.html', 'privacy.html', 'styleguide.html'
];

function getHeaders(urlPath) {
  return new Promise((resolve, reject) => {
    http.get('http://localhost:8000' + urlPath, (res) => {
      res.resume();
      resolve({ status: res.statusCode, headers: res.headers });
    }).on('error', reject);
  });
}

async function inspectPreviewsAtViewport(page, url, width) {
  await page.setViewport({ width, height: 900 });
  await page.goto(url, { waitUntil: 'load' });
  // Scroll preview cards into view so lazy iframes load
  await page.evaluate(async () => {
    const cards = Array.from(document.querySelectorAll('.doc-preview-card'));
    for (const c of cards) {
      c.scrollIntoView();
      await new Promise(r => setTimeout(r, 150));
    }
    window.scrollTo(0, 0);
  });
  await new Promise(r => setTimeout(r, 500));

  return await page.evaluate(() => {
    const overflow = document.documentElement.scrollWidth > window.innerWidth;
    const cards = Array.from(document.querySelectorAll('.doc-preview-card')).map((card, i) => {
      const vp = card.querySelector('.doc-preview-viewport');
      const iframe = card.querySelector('iframe');
      const vpRect = vp.getBoundingClientRect();
      const cardRect = card.getBoundingClientRect();
      const cs = getComputedStyle(iframe);
      return {
        index: i + 1,
        cardW: Math.round(cardRect.width),
        vpW: Math.round(vpRect.width),
        vpH: Math.round(vpRect.height),
        fitsInCard: vpRect.width <= cardRect.width + 0.5,
        cssScaleVar: vp.style.getPropertyValue('--preview-scale') || '0.3526',
        computedTransform: cs.transform
      };
    });
    return { overflow, cards };
  });
}

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // --- 5a: Inspect inside each of the 4 preview iframes on sample-blueprint.html ---
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/sample-blueprint.html', { waitUntil: 'load' });
  await page.evaluate(async () => {
    const cards = Array.from(document.querySelectorAll('.doc-preview-card'));
    for (const c of cards) {
      c.scrollIntoView();
      await new Promise(r => setTimeout(r, 200));
    }
  });
  await new Promise(r => setTimeout(r, 600));

  const iframeInternals = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.doc-preview-viewport iframe')).map((ifr, idx) => {
      const doc = ifr.contentDocument;
      const htmlHasEmbed = doc ? doc.documentElement.classList.contains('is-embed') : false;
      const visiblePages = doc ? Array.from(doc.querySelectorAll('.doc-page')).filter(p => getComputedStyle(p).display !== 'none') : [];
      const activePage = visiblePages[0];
      const cs = activePage ? doc.defaultView.getComputedStyle(activePage) : null;
      return {
        index: idx + 1,
        src: ifr.getAttribute('src'),
        scrollingAttr: ifr.getAttribute('scrolling'),
        htmlHasEmbed,
        visibleDocPagesCount: visiblePages.length,
        docPageComputedW: cs ? cs.width : '',
        docPageComputedH: cs ? cs.height : '',
        docScrollW: doc ? doc.documentElement.scrollWidth : 0,
        docScrollH: doc ? doc.documentElement.scrollHeight : 0
      };
    });
  });

  // --- 5b: Preview wrappers on sample-blueprint.html at 1440, 1024, 768, 390 ---
  const samplePreviewBboxes = {};
  for (const w of [1440, 1024, 768, 390]) {
    samplePreviewBboxes[w] = await inspectPreviewsAtViewport(page, 'http://localhost:8000/sample-blueprint.html', w);
  }

  // --- 5c: Cover preview on index.html and sourcing-blueprint.html ---
  const homePreviewBboxes = {};
  const sourcingPreviewBboxes = {};
  for (const w of [1440, 1024, 768, 390]) {
    homePreviewBboxes[w] = await inspectPreviewsAtViewport(page, 'http://localhost:8000/index.html', w);
    sourcingPreviewBboxes[w] = await inspectPreviewsAtViewport(page, 'http://localhost:8000/sourcing-blueprint.html', w);
  }

  // --- 5e: Overflow + Axe across all 18 pages ---
  const overflowFailures = [];
  for (const p of ALL_PAGES) {
    for (const w of [1440, 1024, 768, 390]) {
      await page.setViewport({ width: w, height: 800 });
      await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
      const ov = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      if (ov) overflowFailures.push({ page: p, width: w });
    }
  }

  await page.setViewport({ width: 1440, height: 900 });
  let totalAxeViolations = 0;
  const axeDetails = [];
  for (const p of ALL_PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
    await page.evaluate(AXE_SRC);
    const axeRes = await page.evaluate(async () => await window.axe.run());
    if (axeRes.violations.length > 0) {
      totalAxeViolations += axeRes.violations.length;
      axeDetails.push({ page: p, violations: axeRes.violations.map(v => v.id) });
    }
  }

  await browser.close();

  // --- 5d: Include lines & Cache-Control headers ---
  const getIncludes = (file) => fs.readFileSync('sourcewright-prototype/' + file, 'utf8')
    .split('\n')
    .filter(l => /<link rel="stylesheet"|<script src=/.test(l))
    .map(l => l.trim());

  const includesIndex = getIncludes('index.html');
  const includesSample = getIncludes('sample-blueprint.html');
  const layoutResp = await getHeaders('/js/layout.js?v=20261201');

  // Em dash scan & canonical audit
  let emDashes = [];
  function scanDash(dir) {
    for (const f of fs.readdirSync(dir)) {
      if (f === 'node_modules' || f === '.git') continue;
      const p = path.join(dir, f);
      if (fs.statSync(p).isDirectory()) scanDash(p);
      else if (/\.(html|js|css|md|txt)$/i.test(f)) {
        const txt = fs.readFileSync(p, 'utf8');
        if (txt.includes('\u2014') || txt.includes('&mdash;')) emDashes.push(p);
      }
    }
  }
  scanDash('sourcewright-prototype');
  scanDash('extract');

  const canonicalOut = execSync('python audit_canonical.py', { encoding: 'utf8' });

  const results = {
    a_iframeInternals: iframeInternals,
    b_samplePreviewBboxes: samplePreviewBboxes,
    c_homePreviewBboxes: homePreviewBboxes,
    c_sourcingPreviewBboxes: sourcingPreviewBboxes,
    d_includes: { index: includesIndex, sampleBlueprint: includesSample },
    d_layoutHeaders: layoutResp.headers,
    e_verification: {
      overflowFailures,
      totalAxeViolations,
      axeDetails,
      canonicalSummary: canonicalOut.split('\n').filter(l => l.includes('SUMMARY')).join('').trim(),
      emDashesCount: emDashes.length
    }
  };

  fs.writeFileSync('qa/verification/PREVIEW_CACHE_RESULTS.json', JSON.stringify(results, null, 2), 'utf8');
  console.log('5a-5e VERIFICATION COMPLETE');
  console.log('5a:', JSON.stringify(iframeInternals));
  console.log('5d cache-control:', layoutResp.headers['cache-control']);
  console.log('5e:', JSON.stringify(results.e_verification));
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
