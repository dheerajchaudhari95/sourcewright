const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const AXE_SRC = fs.readFileSync('qa/verification/node_modules/axe-core/axe.min.js', 'utf8');

const PAGES = [
  'index.html', 'services.html', 'sourcing-blueprint.html', 'how-we-work.html',
  'sample-blueprint.html', 'sample-blueprint-delivery.html', 'independence.html',
  'contact.html', 'who-we-serve.html', 'stage-delivery-installation.html',
  'insights.html', 'insight-article.html', 'about.html', 'quick-fit-check.html',
  'diagnostic-intake.html', 'booking-confirmation.html', 'privacy.html', 'styleguide.html'
];

const VIEWPORTS = [1440, 1024, 768, 390];

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1. OVERFLOW SCAN
  let totalOverflowFailures = 0;
  const overflowDetails = [];

  for (const p of PAGES) {
    for (const w of VIEWPORTS) {
      await page.setViewport({ width: w, height: 800 });
      await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'networkidle0' });

      const overflow = await page.evaluate(() => {
        const docW = document.documentElement.scrollWidth;
        const winW = window.innerWidth;
        return {
          scrollWidth: docW,
          clientWidth: winW,
          hasOverflow: docW > winW
        };
      });

      if (overflow.hasOverflow) {
        totalOverflowFailures++;
        overflowDetails.push({ page: p, width: w, diff: overflow.scrollWidth - overflow.clientWidth });
      }
    }
  }

  // 2. AXE AUDIT
  await page.setViewport({ width: 1440, height: 900 });
  let totalAxeViolations = 0;
  const axeDetails = [];

  for (const p of PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'networkidle0' });
    await page.evaluate(AXE_SRC);

    const results = await page.evaluate(async () => {
      // @ts-ignore
      return await window.axe.run({
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']
        }
      });
    });

    const violations = results.violations || [];
    totalAxeViolations += violations.length;
    if (violations.length > 0) {
      axeDetails.push({
        page: p,
        count: violations.length,
        items: violations.map(v => ({ id: v.id, impact: v.impact, description: v.description }))
      });
    }
  }

  await browser.close();

  // 3. CANONICAL AUDIT
  let canonicalOutput = '';
  let canonicalPass = false;
  try {
    canonicalOutput = execSync('python audit_canonical.py', { encoding: 'utf8' });
    canonicalPass = canonicalOutput.includes('17/17 pages passed');
  } catch (err) {
    canonicalOutput = err.stdout ? err.stdout.toString() : err.message;
    canonicalPass = canonicalOutput.includes('17/17 pages passed');
  }

  // 4. EM DASH SCAN
  let emDashCount = 0;
  const emDashFiles = [];
  function scanDashes(dir) {
    for (const f of fs.readdirSync(dir)) {
      const full = path.join(dir, f);
      if (fs.statSync(full).isDirectory()) {
        if (f !== 'node_modules' && f !== '.git') scanDashes(full);
      } else if (f.endsWith('.html') || f.endsWith('.js') || f.endsWith('.css') || f.endsWith('.txt')) {
        const text = fs.readFileSync(full, 'utf8');
        if (text.includes('\u2014') || text.includes('&mdash;')) {
          emDashCount++;
          emDashFiles.push(full);
        }
      }
    }
  }
  scanDashes('sourcewright-prototype');
  scanDashes('extract');

  const summary = {
    overflow: {
      totalFailures: totalOverflowFailures,
      details: overflowDetails
    },
    axe: {
      totalViolations: totalAxeViolations,
      details: axeDetails
    },
    canonical: {
      passed: canonicalPass,
      rawOutput: canonicalOutput.split('\n').filter(l => l.includes('Frame') || l.includes('SUMMARY')).join('\n')
    },
    emDashes: {
      count: emDashCount,
      files: emDashFiles
    }
  };

  fs.writeFileSync('qa/verification/H7_RESULTS.json', JSON.stringify(summary, null, 2), 'utf8');
  console.log('H7 verification suite completed:');
  console.log(JSON.stringify(summary, null, 2));
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
