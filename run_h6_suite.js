const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  
  // Test at 1440
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/insight-article.html', { waitUntil: 'networkidle0' });

  const metrics1440 = await page.evaluate(() => {
    const col = document.querySelector('.editorial-reading-col');
    const sidebar = document.querySelector('.editorial-sidebar');
    const takeaways = document.querySelector('.key-takeaways-box');
    const colBox = col ? col.getBoundingClientRect() : null;
    const sidebarBox = sidebar ? sidebar.getBoundingClientRect() : null;
    const takeawaysBox = takeaways ? takeaways.getBoundingClientRect() : null;
    return {
      colWidth: colBox ? colBox.width : 0,
      sidebarWidth: sidebarBox ? sidebarBox.width : 0,
      takeawaysWidth: takeawaysBox ? takeawaysBox.width : 0
    };
  });

  // Test at 1920
  await page.setViewport({ width: 1920, height: 1080 });
  await page.goto('http://localhost:8000/insight-article.html', { waitUntil: 'networkidle0' });

  const metrics1920 = await page.evaluate(() => {
    const col = document.querySelector('.editorial-reading-col');
    const sidebar = document.querySelector('.editorial-sidebar');
    const takeaways = document.querySelector('.key-takeaways-box');
    const colBox = col ? col.getBoundingClientRect() : null;
    const sidebarBox = sidebar ? sidebar.getBoundingClientRect() : null;
    const takeawaysBox = takeaways ? takeaways.getBoundingClientRect() : null;
    return {
      colWidth: colBox ? colBox.width : 0,
      sidebarWidth: sidebarBox ? sidebarBox.width : 0,
      takeawaysWidth: takeawaysBox ? takeawaysBox.width : 0
    };
  });

  // Numeral scan on all 18 pages
  const files = fs.readdirSync('sourcewright-prototype').filter(f => f.endsWith('.html'));
  const numeralScanResults = [];

  for (const f of files) {
    await page.goto('http://localhost:8000/' + f, { waitUntil: 'networkidle0' });
    const matches = await page.evaluate(() => {
      const items = Array.from(document.querySelectorAll('li, p, div, span, h1, h2, h3, h4'));
      const found = [];
      const regex = /^\s*(\d+)\s+\1\b/;
      for (const el of items) {
        if (el.children.length === 0 || (el.children.length === 1 && el.firstElementChild.tagName === 'SPAN')) {
          const txt = el.innerText?.trim() || '';
          if (regex.test(txt)) {
            found.push(txt.slice(0, 60));
          }
        }
      }
      return found;
    });

    if (matches.length > 0) {
      numeralScanResults.push({ file: f, matches });
    }
  }

  await browser.close();

  const results = {
    metrics1440,
    metrics1920,
    numeralScanResults
  };

  fs.writeFileSync('qa/verification/H6_RESULTS.json', JSON.stringify(results, null, 2), 'utf8');
  console.log('H6 test suite completed:');
  console.log(JSON.stringify(results, null, 2));
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
