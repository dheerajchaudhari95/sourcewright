const puppeteer = require('puppeteer-core');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

async function inspectLayout() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/insight-article.html', { waitUntil: 'load' });

  const metrics = await page.evaluate(() => {
    const container = document.querySelector('.section--bordered .container');
    const grid = document.querySelector('.section--bordered .grid-12');
    const sidebar = grid ? grid.children[0] : null;
    const body = grid ? grid.children[1] : null;
    const takeaways = body ? body.querySelector('div') : null;
    const p = body ? body.querySelector('p') : null;

    return {
      container: container ? container.getBoundingClientRect() : null,
      grid: grid ? grid.getBoundingClientRect() : null,
      sidebar: sidebar ? sidebar.getBoundingClientRect() : null,
      body: body ? body.getBoundingClientRect() : null,
      takeaways: takeaways ? takeaways.getBoundingClientRect() : null,
      firstParagraph: p ? p.getBoundingClientRect() : null,
      bodyComputed: body ? {
        width: getComputedStyle(body).width,
        gridColumn: getComputedStyle(body).gridColumn,
        gridColumnStart: getComputedStyle(body).gridColumnStart,
        gridColumnEnd: getComputedStyle(body).gridColumnEnd
      } : null
    };
  });

  console.log(JSON.stringify(metrics, null, 2));
  await browser.close();
}

inspectLayout().catch(console.error);
