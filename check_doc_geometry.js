const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1200, height: 1200 });
  await page.goto('http://localhost:8000/sample-blueprint-document.html', { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);

  const pages = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.doc-page')).map((el, idx) => {
      const h2 = el.querySelector('h2');
      return {
        page: idx + 1,
        id: el.id,
        title: h2 ? h2.innerText.trim() : '',
        clientWidth: el.clientWidth,
        scrollWidth: el.scrollWidth,
        clientHeight: el.clientHeight,
        scrollHeight: el.scrollHeight,
        clipsH: el.scrollHeight > el.clientHeight,
        clipsW: el.scrollWidth > el.clientWidth
      };
    });
  });

  await browser.close();
  console.table(pages);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
