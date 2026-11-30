const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1200, height: 1200 });
  await page.goto('http://localhost:8000/sample-blueprint-document.html', { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  const metrics = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.doc-page')).map((p, idx) => {
      const header = p.querySelector('.doc-running-header');
      const footer = p.querySelector('.doc-running-footer');
      const content = p.querySelector('.doc-content');
      const watermark = p.querySelector('.doc-watermark');

      const pRect = p.getBoundingClientRect();
      const fRect = footer ? footer.getBoundingClientRect() : null;
      const cRect = content ? content.getBoundingClientRect() : null;

      // Find the last visible child inside .doc-content
      const children = content ? Array.from(content.children) : [];
      let lastBottom = cRect ? cRect.top : 0;
      for (const ch of children) {
        const r = ch.getBoundingClientRect();
        if (r.bottom > lastBottom) lastBottom = r.bottom;
      }

      const contentTop = cRect ? cRect.top : pRect.top;
      const availableHeight = fRect ? (fRect.top - contentTop) : (pRect.bottom - contentTop);
      const usedHeight = lastBottom - contentTop;
      const gap = fRect ? (fRect.top - lastBottom) : 0;
      const fillRatio = availableHeight > 0 ? Math.round((usedHeight / availableHeight) * 100) : 0;

      return {
        page: idx + 1,
        gapPx: Math.round(gap),
        fillPct: fillRatio,
        hasHeader: !!header,
        hasWatermark: !!(watermark && watermark.innerText.trim() === 'SAMPLE')
      };
    });
  });

  await browser.close();
  console.table(metrics);
}

run().catch(console.error);
