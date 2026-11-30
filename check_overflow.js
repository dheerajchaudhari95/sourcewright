const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

const PROTOTYPE_DIR = path.join(__dirname, 'sourcewright-prototype');

const PAGES = [
  'index.html', 'services.html', 'sourcing-blueprint.html', 'how-we-work.html',
  'sample-blueprint.html', 'sample-blueprint-delivery.html', 'independence.html',
  'contact.html', 'who-we-serve.html', 'stage-delivery-installation.html',
  'insights.html', 'insight-article.html', 'about.html', 'quick-fit-check.html',
  'diagnostic-intake.html', 'booking-confirmation.html', 'privacy.html'
];

async function checkOverflow() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  const results = [];

  for (const pageName of PAGES) {
    const filePath = path.join(PROTOTYPE_DIR, pageName);
    const fileUrl = 'file:///' + filePath.replace(/\\/g, '/');

    for (const vp of [{ name: 'Desktop 1440', width: 1440, height: 900 }, { name: 'Mobile 390', width: 390, height: 844 }]) {
      await page.setViewport({ width: vp.width, height: vp.height });
      await page.goto(fileUrl, { waitUntil: 'load', timeout: 10000 });

      const overflow = await page.evaluate(() => {
        return {
          scrollWidth: document.documentElement.scrollWidth,
          clientWidth: document.documentElement.clientWidth,
          hasOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth
        };
      });

      if (overflow.hasOverflow) {
        console.log(`[OVERFLOW] ${pageName} on ${vp.name}: scrollWidth=${overflow.scrollWidth}, clientWidth=${overflow.clientWidth}`);
        results.push({ page: pageName, viewport: vp.name, overflow });
      }
    }
  }

  await browser.close();
  if (results.length === 0) {
    console.log('Zero layout overflow issues found across all 17 pages on both 1440px and 390px viewports!');
  }
}

checkOverflow().catch(console.error);
