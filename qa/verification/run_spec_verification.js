const http = require('http');
const fs = require('fs');
const path = require('path');
const puppeteer = require('./node_modules/puppeteer-core');

const PORT = 54242;
const BASE_URL = `http://127.0.0.1:${PORT}`;
const PROTOTYPE_DIR = path.resolve('d:/DPM/sourcewright-prototype');

const PAGES = [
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
  'privacy.html',
  'styleguide.html'
];

function startServer() {
  const server = http.createServer((req, res) => {
    let reqPath = req.url.split('?')[0];
    if (reqPath === '/') reqPath = '/index.html';
    const filePath = path.join(PROTOTYPE_DIR, reqPath);
    if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
      res.writeHead(404);
      res.end('Not found');
      return;
    }
    const ext = path.extname(filePath).toLowerCase();
    const mimeTypes = {
      '.html': 'text/html; charset=utf-8',
      '.css': 'text/css; charset=utf-8',
      '.js': 'application/javascript; charset=utf-8',
      '.json': 'application/json; charset=utf-8',
      '.png': 'image/png',
      '.woff2': 'font/woff2'
    };
    res.writeHead(200, { 'Content-Type': mimeTypes[ext] || 'application/octet-stream' });
    fs.createReadStream(filePath).pipe(res);
  });
  return new Promise((resolve) => {
    server.listen(PORT, '127.0.0.1', () => resolve(server));
  });
}

async function run() {
  const server = await startServer();
  const tmpDir = path.join(process.env.TEMP || 'C:\\Windows\\Temp', `pup_spec_${Date.now()}_${Math.floor(Math.random()*10000)}`);
  fs.mkdirSync(tmpDir, { recursive: true });

  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    userDataDir: tmpDir,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu']
  });

  const page = await browser.newPage();
  const axeSource = fs.readFileSync(path.join(__dirname, 'node_modules/axe-core/axe.min.js'), 'utf8');

  console.log('=== RUNNING SPEC VERIFICATION ===');

  // --- 1. COMPUTED VALUES AT 1440 & 390 (STEP 7) ---
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'domcontentloaded' });

  const comp1440 = await page.evaluate(() => {
    const getStyles = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return { fontSize: 'N/A', lineHeight: 'N/A' };
      const cs = window.getComputedStyle(el);
      return { fontSize: cs.fontSize, lineHeight: cs.lineHeight };
    };
    const sec = document.querySelector('.section');
    return {
      h1: getStyles('h1.display-title, h1'),
      h2: getStyles('.h2-title'),
      h3: getStyles('.h3-title'),
      p: getStyles('.body-text'),
      eyebrow: getStyles('.eyebrow'),
      sectionPadding: sec ? window.getComputedStyle(sec).paddingTop : 'N/A'
    };
  });

  await page.setViewport({ width: 390, height: 844 });
  await page.reload({ waitUntil: 'domcontentloaded' });

  const comp390 = await page.evaluate(() => {
    const getStyles = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return { fontSize: 'N/A', lineHeight: 'N/A' };
      const cs = window.getComputedStyle(el);
      return { fontSize: cs.fontSize, lineHeight: cs.lineHeight };
    };
    const sec = document.querySelector('.section');
    return {
      h1: getStyles('h1.display-title, h1'),
      h2: getStyles('.h2-title'),
      h3: getStyles('.h3-title'),
      p: getStyles('.body-text'),
      eyebrow: getStyles('.eyebrow'),
      sectionPadding: sec ? window.getComputedStyle(sec).paddingTop : 'N/A'
    };
  });

  console.log('\n--- COMPUTED VALUES ---');
  console.log('Hero H1:      1440 =', comp1440.h1.fontSize, '/', comp1440.h1.lineHeight, '| 390 =', comp390.h1.fontSize, '/', comp390.h1.lineHeight);
  console.log('Section H2:   1440 =', comp1440.h2.fontSize, '/', comp1440.h2.lineHeight, '| 390 =', comp390.h2.fontSize, '/', comp390.h2.lineHeight);
  console.log('Section H3:   1440 =', comp1440.h3.fontSize, '/', comp1440.h3.lineHeight, '| 390 =', comp390.h3.fontSize, '/', comp390.h3.lineHeight);
  console.log('Body p:       1440 =', comp1440.p.fontSize, '/', comp1440.p.lineHeight, '| 390 =', comp390.p.fontSize, '/', comp390.p.lineHeight);
  console.log('Eyebrow:      1440 =', comp1440.eyebrow.fontSize, '/', comp1440.eyebrow.lineHeight, '| 390 =', comp390.eyebrow.fontSize, '/', comp390.eyebrow.lineHeight);
  console.log('Sec Padding:  1440 =', comp1440.sectionPadding, '| 390 =', comp390.sectionPadding);

  // --- 2. SAMPLE BLUEPRINT BANNER (STEP 3) ---
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/sample-blueprint.html`, { waitUntil: 'domcontentloaded' });
  const bpBanner = await page.evaluate(() => {
    const el = document.querySelector('.callout-banner--fictional');
    return el ? el.textContent.trim().replace(/\s+/g, ' ') : 'NOT FOUND';
  });
  await page.goto(`${BASE_URL}/sample-blueprint-delivery.html`, { waitUntil: 'domcontentloaded' });
  const bpdBanner = await page.evaluate(() => {
    const el = document.querySelector('.callout-banner--fictional');
    return el ? el.textContent.trim().replace(/\s+/g, ' ') : 'NOT FOUND';
  });
  console.log('\n--- BANNER TEXT ---');
  console.log('sample-blueprint.html banner:', bpBanner);
  console.log('sample-blueprint-delivery.html banner:', bpdBanner);

  // --- 3. SAMPLE BLUEPRINT AT 390 (STEP 4) ---
  await page.setViewport({ width: 390, height: 844 });
  await page.goto(`${BASE_URL}/sample-blueprint.html`, { waitUntil: 'domcontentloaded' });
  const bp390 = await page.evaluate(() => {
    const prioritiesCard = document.querySelector('.content-card h3')?.textContent.includes('Priorities') ||
      Array.from(document.querySelectorAll('.content-card')).some(c => c.textContent.includes('Priorities for the next 90 days'));
    const legend = Array.from(document.querySelectorAll('h2')).some(h => h.textContent.includes('How to read this blueprint'));
    const table = document.querySelector('table');
    const tableDisplay = table ? window.getComputedStyle(table).display : null;
    const isStacked = tableDisplay === 'block' || window.getComputedStyle(document.querySelector('tr') || document.body).display === 'block';
    return {
      prioritiesCard: prioritiesCard ? 'yes' : 'no',
      legend: legend ? 'yes' : 'no',
      signalsStacked: isStacked ? 'yes' : 'no'
    };
  });
  console.log('\n--- SAMPLE BLUEPRINT AT 390 ---');
  console.log('Priorities card:', bp390.prioritiesCard);
  console.log('Legend:', bp390.legend);
  console.log('Signals table in stacked-row form:', bp390.signalsStacked);

  // --- 4. INSIGHTS HUB FEATURED ARTICLE (STEP 5) ---
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/insights.html`, { waitUntil: 'domcontentloaded' });
  const insightsInfo = await page.evaluate(() => {
    const feat = document.querySelector('.featured-article-block') || document.querySelector('section.section--bordered .content-card');
    const titleLink = feat ? feat.querySelector('h2 a') : null;
    const cards = Array.from(document.querySelectorAll('.article-card'));
    const countLabel = document.getElementById('article-count')?.textContent.trim();
    return {
      title: titleLink ? titleLink.textContent.trim() : 'NOT FOUND',
      href: titleLink ? titleLink.getAttribute('href') : 'NOT FOUND',
      className: feat ? feat.className : 'NOT FOUND',
      totalCards: cards.length,
      visibleCardsAll: cards.filter(c => window.getComputedStyle(c).display !== 'none').length,
      countLabel: countLabel || 'NOT FOUND'
    };
  });
  console.log('\n--- INSIGHTS HUB ---');
  console.log('Featured title:', insightsInfo.title);
  console.log('Featured href:', insightsInfo.href);
  console.log('Featured class:', insightsInfo.className);
  console.log('Visible cards for All:', insightsInfo.visibleCardsAll);
  console.log('Count label:', insightsInfo.countLabel);

  // --- 5. OVERFLOW AUDIT (STEP 6) ---
  console.log('\n--- OVERFLOW AUDIT (1440, 1024, 768, 390) ---');
  let overflowFailures = 0;
  const viewports = [1440, 1024, 768, 390];
  for (const vp of viewports) {
    await page.setViewport({ width: vp, height: 800 });
    for (const p of PAGES) {
      await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'domcontentloaded' });
      const overflow = await page.evaluate((width) => {
        const docWidth = document.documentElement.scrollWidth;
        const bodyWidth = document.body ? document.body.scrollWidth : 0;
        const maxScroll = Math.max(docWidth, bodyWidth);
        return maxScroll > width;
      }, vp);
      if (overflow) {
        console.log(`FAIL: ${p} at ${vp}px`);
        overflowFailures++;
      }
    }
  }
  console.log(`Total Overflow Failures: ${overflowFailures}`);

  // --- 6. AXE AUDIT (STEP 6) ---
  console.log('\n--- AXE-CORE AUDIT ---');
  let totalAxeViolations = 0;
  await page.setViewport({ width: 1440, height: 900 });
  for (const p of PAGES) {
    await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'domcontentloaded' });
    await page.evaluate(axeSource);
    const results = await page.evaluate(async () => {
      return await axe.run({
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']
        }
      });
    });
    const violationCount = results.violations ? results.violations.length : 0;
    if (violationCount > 0) {
      console.log(`VIOLATIONS on ${p}: ${violationCount}`);
      results.violations.forEach(v => {
        console.log(`  - [${v.id}]: ${v.description} (${v.nodes.length} nodes)`);
      });
      totalAxeViolations += violationCount;
    }
  }
  console.log(`Total Axe Violations: ${totalAxeViolations}`);

  await browser.close();
  server.close();
  try {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  } catch (e) {}

  console.log('\n=== SPEC VERIFICATION COMPLETED ===');
}

run().catch(err => {
  console.error('ERROR in test run:', err);
  process.exit(1);
});
