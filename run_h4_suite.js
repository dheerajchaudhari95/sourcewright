const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  // Test 1: Clean profile default
  const page1 = await browser.newPage();
  await page1.goto('http://localhost:8000/diagnostic-intake.html', { waitUntil: 'networkidle0' });
  const cleanStep = await page1.evaluate(() => {
    const activeNav = document.querySelector('.step-nav--active')?.innerText?.trim() || '';
    const visiblePane = Array.from(document.querySelectorAll('.wizard-pane')).find(p => getComputedStyle(p).display !== 'none');
    return {
      activeNav,
      visiblePaneId: visiblePane ? visiblePane.id : ''
    };
  });
  await page1.close();

  // Test 2: ?step=3 query param
  const page2 = await browser.newPage();
  await page2.goto('http://localhost:8000/diagnostic-intake.html?step=3', { waitUntil: 'networkidle0' });
  const step3Res = await page2.evaluate(() => {
    const activeNav = document.querySelector('.step-nav--active')?.innerText?.trim() || '';
    const visiblePane = Array.from(document.querySelectorAll('.wizard-pane')).find(p => getComputedStyle(p).display !== 'none');
    return {
      activeNav,
      visiblePaneId: visiblePane ? visiblePane.id : ''
    };
  });
  await page2.close();

  await browser.close();

  const results = {
    cleanProfile: {
      expectedPane: 'pane-1',
      actualPane: cleanStep.visiblePaneId,
      progressText: cleanStep.activeProgress,
      pass: cleanStep.visiblePaneId === 'pane-1'
    },
    step3Param: {
      expectedPane: 'pane-3',
      actualPane: step3Res.visiblePaneId,
      progressText: step3Res.activeProgress,
      pass: step3Res.visiblePaneId === 'pane-3'
    }
  };

  fs.writeFileSync('qa/verification/H4_RESULTS.json', JSON.stringify(results, null, 2), 'utf8');
  console.log('H4 test suite completed:');
  console.log(results);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
