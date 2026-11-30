const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

const QA_DIR = path.join(__dirname, 'sourcewright-prototype', 'qa');

async function testFixes() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  const viewports = [
    { width: 1440, height: 900, name: '1440' },
    { width: 1024, height: 800, name: '1024' },
    { width: 390, height: 844, name: '390' }
  ];

  console.log('Testing insight-article.html...');
  for (const vp of viewports) {
    await page.setViewport({ width: vp.width, height: vp.height });
    await page.goto('http://localhost:8000/insight-article.html', { waitUntil: 'load' });

    const data = await page.evaluate(() => {
      const sidebar = document.querySelector('.editorial-sidebar');
      const readingCol = document.querySelector('.editorial-reading-col');
      const takeaways = readingCol ? readingCol.querySelector('div') : null;
      const firstP = readingCol ? readingCol.querySelector('p') : null;
      const table = readingCol ? readingCol.querySelector('.data-table') : null;
      const tableContainer = readingCol ? readingCol.querySelector('.table-container') : null;

      return {
        overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        scrollWidth: document.documentElement.scrollWidth,
        clientWidth: document.documentElement.clientWidth,
        sidebarWidth: sidebar ? sidebar.offsetWidth : null,
        readingColWidth: readingCol ? readingCol.offsetWidth : null,
        takeawaysWidth: takeaways ? takeaways.offsetWidth : null,
        takeawaysHeight: takeaways ? takeaways.offsetHeight : null,
        paragraphWidth: firstP ? firstP.offsetWidth : null,
        tableWidth: table ? table.offsetWidth : null,
        tableContainerScrollWidth: tableContainer ? tableContainer.scrollWidth : null,
        tableContainerClientWidth: tableContainer ? tableContainer.clientWidth : null
      };
    });

    console.log(`[insight-article @ ${vp.name}px]:`, JSON.stringify(data));
    await page.screenshot({ path: path.join(QA_DIR, `insight-article-${vp.name}.png`), fullPage: false });
  }

  console.log('\nTesting privacy.html...');
  for (const vp of viewports) {
    await page.setViewport({ width: vp.width, height: vp.height });
    await page.goto('http://localhost:8000/privacy.html', { waitUntil: 'load' });

    const data = await page.evaluate(() => {
      const sidebar = document.querySelector('.editorial-sidebar');
      const readingCol = document.querySelector('.editorial-reading-col');
      return {
        overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        sidebarWidth: sidebar ? sidebar.offsetWidth : null,
        readingColWidth: readingCol ? readingCol.offsetWidth : null
      };
    });

    console.log(`[privacy @ ${vp.name}px]:`, JSON.stringify(data));
    await page.screenshot({ path: path.join(QA_DIR, `privacy-${vp.name}.png`), fullPage: false });
  }

  // Also verify contact, intake, quick-fit
  for (const pageName of ['contact.html', 'diagnostic-intake.html', 'quick-fit-check.html']) {
    console.log(`\nTesting ${pageName}...`);
    for (const vp of viewports) {
      await page.setViewport({ width: vp.width, height: vp.height });
      await page.goto(`http://localhost:8000/${pageName}`, { waitUntil: 'load' });

      const data = await page.evaluate(() => {
        const grid = document.querySelector('.grid-12');
        const cols = grid ? Array.from(grid.children).map(c => c.offsetWidth) : [];
        return {
          overflow: document.documentElement.scrollWidth > document.documentElement.clientWidth,
          colWidths: cols
        };
      });
      console.log(`[${pageName} @ ${vp.name}px]:`, JSON.stringify(data));
    }
  }

  await browser.close();
  console.log('\nAll tests and screenshots completed successfully!');
}

testFixes().catch(console.error);
