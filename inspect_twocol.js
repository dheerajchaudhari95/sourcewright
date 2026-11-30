const puppeteer = require('puppeteer-core');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

const PAGES = ['insight-article.html', 'privacy.html', 'diagnostic-intake.html', 'contact.html', 'quick-fit-check.html'];

async function inspectAllTwoCol() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });

  for (const p of PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
    const colWidths = await page.evaluate(() => {
      const grid = document.querySelector('.grid-12');
      if (!grid) return null;
      return Array.from(grid.children).map(c => ({
        tag: c.tagName,
        style: c.getAttribute('style'),
        width: getComputedStyle(c).width,
        inlineWidth: c.offsetWidth
      }));
    });
    console.log(`\n--- ${p} ---`);
    console.log(JSON.stringify(colWidths, null, 2));
  }

  await browser.close();
}

inspectAllTwoCol().catch(console.error);
