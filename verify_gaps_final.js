const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const AXE_SRC = fs.readFileSync('qa/verification/node_modules/axe-core/axe.min.js', 'utf8');

const ALL_PAGES = [
  'index.html', 'services.html', 'sourcing-blueprint.html', 'how-we-work.html',
  'sample-blueprint.html', 'sample-blueprint-document.html', 'independence.html',
  'contact.html', 'who-we-serve.html', 'stage-delivery-installation.html',
  'insights.html', 'insight-article.html', 'about.html', 'quick-fit-check.html',
  'diagnostic-intake.html', 'booking-confirmation.html', 'privacy.html', 'styleguide.html'
];

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1, 2, 3, 4, 5, 6 on sample-blueprint-document.html
  await page.setViewport({ width: 1200, height: 1200 });
  await page.goto('http://localhost:8000/sample-blueprint-document.html', { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  const docData = await page.evaluate(() => {
    const breadcrumb = document.querySelector('.breadcrumb')?.innerText.replace(/\s+/g, ' ').trim() || '';
    const footerHasDocLink = !!Array.from(document.querySelectorAll('.footer a')).find(a => a.innerText.includes('Sample Blueprint Document'));

    const pages = Array.from(document.querySelectorAll('.doc-page')).map((p, idx) => {
      const header = p.querySelector('.doc-running-header');
      const footer = p.querySelector('.doc-running-footer');
      const content = p.querySelector('.doc-content');
      const watermark = p.querySelector('.doc-watermark');
      const h2 = p.querySelector('h2')?.innerText.trim() || '';

      const pRect = p.getBoundingClientRect();
      const fRect = footer ? footer.getBoundingClientRect() : null;
      const cRect = content ? content.getBoundingClientRect() : null;
      let lastBottom = cRect ? cRect.top : 0;
      if (content) {
        for (const ch of Array.from(content.children)) {
          const r = ch.getBoundingClientRect();
          if (r.bottom > lastBottom) lastBottom = r.bottom;
        }
      }
      const contentTop = cRect ? cRect.top : pRect.top;
      const availableHeight = fRect ? (fRect.top - contentTop) : (pRect.bottom - contentTop);
      const usedHeight = lastBottom - contentTop;
      const gap = fRect ? (fRect.top - lastBottom) : 0;
      const fillPct = availableHeight > 0 ? Math.round((usedHeight / availableHeight) * 100) : 0;

      // Chart & table check for pages 5-10
      const svg = p.querySelector('.doc-chart-wrap svg');
      const table = p.querySelector('.doc-table');
      const rects = svg ? Array.from(svg.querySelectorAll('rect')).map(r => r.getAttribute('fill')) : [];
      const thScopes = table ? Array.from(table.querySelectorAll('th[scope]')).length : 0;

      return {
        page: idx + 1,
        title: h2,
        gapPx: Math.round(gap),
        fillPct,
        hasHeader: !!header,
        hasWatermark: !!(watermark && watermark.innerText.trim() === 'SAMPLE'),
        chart: svg ? {
          role: svg.getAttribute('role'),
          ariaLabel: svg.getAttribute('aria-label'),
          barFills: rects,
          thScopes
        } : null,
        innerText: p.innerText.trim()
      };
    });

    const coverTableText = document.querySelector('#page-1 .doc-table')?.innerText.replace(/\s+/g, ' ').trim() || '';
    return { breadcrumb, footerHasDocLink, coverTableText, pages };
  });

  // 6. Full visible text of sample-blueprint.html
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/sample-blueprint.html', { waitUntil: 'load' });
  const gatewayText = await page.evaluate(() => document.querySelector('main').innerText.trim());

  // 5. Accordion aria-hidden check
  await page.goto('http://localhost:8000/services.html', { waitUntil: 'load' });
  const accordionCheck = await page.evaluate(() => {
    const icons = Array.from(document.querySelectorAll('.accordion-icon'));
    const allHidden = icons.every(i => i.getAttribute('aria-hidden') === 'true');
    return { count: icons.length, allAriaHidden: allHidden };
  });

  // 7. Overflow across all 18 pages at 1440, 1024, 768, 390
  const overflowFailures = [];
  for (const p of ALL_PAGES) {
    for (const w of [1440, 1024, 768, 390]) {
      await page.setViewport({ width: w, height: 800 });
      await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
      const ov = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
      if (ov) overflowFailures.push({ page: p, width: w });
    }
  }

  // 7. Axe across all 18 pages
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

  // Em dash scan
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

  const out = {
    docData,
    gatewayText,
    accordionCheck,
    overflowFailures,
    totalAxeViolations,
    axeDetails,
    emDashesCount: emDashes.length,
    canonicalSummary: canonicalOut.split('\n').filter(l => l.includes('SUMMARY')).join('').trim()
  };

  fs.writeFileSync('qa/verification/GAPS_FINAL_RESULTS.json', JSON.stringify(out, null, 2), 'utf8');
  console.log('GAPS FINAL VERIFICATION COMPLETE');
  console.log('Breadcrumb:', docData.breadcrumb);
  console.log('Footer has Sample Blueprint Document:', docData.footerHasDocLink);
  console.log('Accordion check:', accordionCheck);
  console.log('Overflow failures:', overflowFailures.length);
  console.log('Axe violations:', totalAxeViolations);
  console.log('Em dashes:', emDashes.length);
  console.log('Canonical:', out.canonicalSummary);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
