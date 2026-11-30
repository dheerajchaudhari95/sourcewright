const puppeteer = require('./node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE_URL = 'http://localhost:8000';
const PROTOTYPE_DIR = path.resolve(__dirname, '../../sourcewright-prototype');
const EVIDENCE_FILE = path.resolve(__dirname, 'evidence/section_a.txt');

const EXPECTED_PAGES = [
  'index.html',
  'services.html',
  'sourcing-blueprint.html',
  'how-we-work.html',
  'sample-blueprint.html',
  'sample-blueprint-delivery.html',
  'independence.html',
  'contact.html',
  'who-we-serve.html',
  'stage-delivery-installation.html',
  'insights.html',
  'insight-article.html',
  'about.html',
  'quick-fit-check.html',
  'diagnostic-intake.html',
  'booking-confirmation.html',
  'privacy.html'
];

(async () => {
  let logOutput = [];
  function log(str) {
    console.log(str);
    logOutput.push(str);
  }

  log('=== SECTION A: PAGE INVENTORY, REACHABILITY & LINK AUDIT ===\n');

  // Find all HTML files in PROTOTYPE_DIR
  const allFiles = fs.readdirSync(PROTOTYPE_DIR);
  const htmlFiles = allFiles.filter(f => f.endsWith('.html'));
  const extraFiles = htmlFiles.filter(f => !EXPECTED_PAGES.includes(f));

  log(`A1: PAGE INVENTORY`);
  log(`Total expected pages: ${EXPECTED_PAGES.length}`);
  log(`HTML files found in prototype dir: ${htmlFiles.length}`);
  log(`Extra HTML files: ${extraFiles.length > 0 ? extraFiles.join(', ') : 'None'}\n`);

  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const pageData = {};
  const linkGraph = {}; // page -> Set of links
  const allLinksFound = [];

  for (const pageName of EXPECTED_PAGES) {
    const filePath = path.join(PROTOTYPE_DIR, pageName);
    const exists = fs.existsSync(filePath);
    const url = `${BASE_URL}/${pageName}`;

    const page = await browser.newPage();
    const consoleErrors = [];
    const failedRequests = [];

    page.on('console', msg => {
      if (msg.type() === 'error') {
        consoleErrors.push(msg.text());
      }
    });

    page.on('requestfailed', request => {
      failedRequests.push(`${request.url()} (${request.failure().errorText})`);
    });

    let status = 'ERR';
    let title = '';
    let metaDesc = '';
    let h1Texts = [];
    let pageLinks = [];

    try {
      const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 10000 });
      status = response ? response.status() : 'N/A';
      title = await page.title();

      metaDesc = await page.$eval('meta[name="description"]', el => el.getAttribute('content')).catch(() => '(None)');
      h1Texts = await page.$$eval('h1', els => els.map(e => e.innerText.trim().replace(/\s+/g, ' ')));

      // Extract all links
      pageLinks = await page.$$eval('a[href]', els => els.map(e => ({
        text: e.innerText.trim(),
        href: e.getAttribute('href'),
        raw: e.outerHTML
      })));

      // Check JS navigation buttons
      const jsNavs = await page.$$eval('[onclick], button[data-target], [data-href]', els => els.map(e => ({
        tag: e.tagName,
        text: e.innerText.trim(),
        onclick: e.getAttribute('onclick'),
        dataTarget: e.getAttribute('data-target') || e.getAttribute('data-href')
      })));

      pageData[pageName] = {
        exists,
        status,
        title,
        metaDesc,
        h1Count: h1Texts.length,
        h1Text: h1Texts.join(' | ') || '(None)',
        consoleErrors,
        failedRequests,
        links: pageLinks,
        jsNavs
      };

      linkGraph[pageName] = new Set();
      for (const l of pageLinks) {
        allLinksFound.push({ from: pageName, ...l });
        let h = l.href;
        if (h && !h.startsWith('http') && !h.startsWith('mailto') && !h.startsWith('tel') && !h.startsWith('#')) {
          let clean = h.split('?')[0].split('#')[0];
          if (clean.startsWith('/')) clean = clean.substring(1);
          if (clean === '') clean = 'index.html';
          linkGraph[pageName].add(clean);
        }
      }

    } catch (err) {
      log(`Error loading ${pageName}: ${err.message}`);
      pageData[pageName] = {
        exists,
        status: 'CRASH',
        title: '',
        metaDesc: '',
        h1Count: 0,
        h1Text: '(Crash)',
        consoleErrors: [err.message],
        failedRequests: []
      };
    } finally {
      await page.close();
    }
  }

  // Print Inventory Table
  log('| Page File | Exists | Status | H1 Count | H1 Text | Title | Meta Description | Console Errors | Failed Requests |');
  log('|---|---|---|---|---|---|---|---|---|');
  for (const p of EXPECTED_PAGES) {
    const d = pageData[p];
    log(`| ${p} | ${d.exists ? 'Yes' : 'No'} | ${d.status} | ${d.h1Count} | ${d.h1Text} | ${d.title} | ${d.metaDesc} | ${d.consoleErrors.length} | ${d.failedRequests.length} |`);
  }
  log('');

  // A2. Reachability analysis
  log('A2: REACHABILITY & ORPHAN CHECK');
  // Build reverse link map
  const incomingLinks = {};
  for (const p of EXPECTED_PAGES) incomingLinks[p] = [];

  for (const p of EXPECTED_PAGES) {
    if (linkGraph[p]) {
      for (const target of linkGraph[p]) {
        if (incomingLinks[target]) {
          incomingLinks[target].push(p);
        }
      }
    }
  }

  // BFS from index.html
  const queue = [{ page: 'index.html', dist: 0 }];
  const visitedDist = { 'index.html': 0 };

  while (queue.length > 0) {
    const { page, dist } = queue.shift();
    const neighbors = linkGraph[page] || [];
    for (const n of neighbors) {
      if (visitedDist[n] === undefined && EXPECTED_PAGES.includes(n)) {
        visitedDist[n] = dist + 1;
        queue.push({ page: n, dist: dist + 1 });
      }
    }
  }

  log('| Page | Distance from Home (clicks) | Incoming Links From | Reachable <= 3 clicks |');
  log('|---|---|---|---|');
  let orphans = [];
  for (const p of EXPECTED_PAGES) {
    const d = visitedDist[p] !== undefined ? visitedDist[p] : 'UNREACHABLE';
    const inc = incomingLinks[p].join(', ') || 'None';
    const reachable = visitedDist[p] !== undefined && visitedDist[p] <= 3;
    log(`| ${p} | ${d} | ${inc} | ${reachable ? 'PASS' : 'FAIL'} |`);
    if (incomingLinks[p].length === 0) orphans.push(p);
  }
  log(`\nOrphan pages (no incoming links): ${orphans.length > 0 ? orphans.join(', ') : 'None'}\n`);

  // A3. Link audit
  log('A3: LINK AUDIT');
  log(`Total links crawled: ${allLinksFound.length}`);

  let brokenLinks = [];
  let hashLinks = [];
  let intentionalStubs = [];
  let accidentalHash = [];

  for (const l of allLinksFound) {
    const h = l.href;
    if (h === '#' || h.startsWith('#')) {
      hashLinks.push(l);
      // Check if intentional stub:
      // In the Figma plan, 5 stage pages do not have separate pages (only stage 6 delivery-installation has a page).
      // So stages 1-5 linking to # are intentional stubs.
      if (l.text.toLowerCase().includes('component production') ||
          l.text.toLowerCase().includes('panel processing') ||
          l.text.toLowerCase().includes('finishing') ||
          l.text.toLowerCase().includes('hardware') ||
          l.text.toLowerCase().includes('assembly') ||
          l.text.toLowerCase().includes('stage')) {
        intentionalStubs.push(l);
      } else {
        accidentalHash.push(l);
      }
    } else if (!h.startsWith('http') && !h.startsWith('mailto') && !h.startsWith('tel')) {
      let target = h.split('?')[0].split('#')[0];
      if (target.startsWith('/')) target = target.substring(1);
      if (target === '') target = 'index.html';
      const targetPath = path.join(PROTOTYPE_DIR, target);
      if (!fs.existsSync(targetPath)) {
        brokenLinks.push({ ...l, target });
      }
    }
  }

  log(`Broken links count: ${brokenLinks.length}`);
  if (brokenLinks.length > 0) {
    for (const b of brokenLinks) log(`  - [BROKEN] from ${b.from}: text="${b.text}" target="${b.target}"`);
  } else {
    log('  No broken internal links found.');
  }

  log(`Hash '#' links count: ${hashLinks.length}`);
  log(`  - Intentional stage stubs (#): ${intentionalStubs.length}`);
  for (const s of intentionalStubs) log(`    * from ${s.from}: text="${s.text}"`);
  log(`  - Other/accidental hash links (#): ${accidentalHash.length}`);
  for (const a of accidentalHash) log(`    * from ${a.from}: text="${a.text}" href="${a.href}"`);

  await browser.close();

  fs.writeFileSync(EVIDENCE_FILE, logOutput.join('\n'), 'utf-8');
  log(`\nSection A complete. Saved to ${EVIDENCE_FILE}`);
})();
