const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const testCases = [
    {
      name: 'Case 1: Q6 Yes',
      answers: { 1: 'Residential furniture', 2: '10 to 50', 3: 'Adding capacity', 4: 'In 3 to 6 months', 5: 'Entirely in-house', 6: 'Yes' },
      expectedTitle: 'Probably not the right fit'
    },
    {
      name: 'Case 2: Q1 Something else',
      answers: { 1: 'Something else', 2: '10 to 50', 3: 'Adding capacity', 4: 'In 3 to 6 months', 5: 'Entirely in-house', 6: 'No, I want to decide myself' },
      expectedTitle: 'Probably not the right fit'
    },
    {
      name: 'Case 3: Q1 Office or hospitality furniture',
      answers: { 1: 'Office or hospitality furniture', 2: '10 to 50', 3: 'Adding capacity', 4: 'In 3 to 6 months', 5: 'Entirely in-house', 6: 'No, I want to decide myself' },
      expectedTitle: 'Possibly a fit, scope first'
    },
    {
      name: 'Case 4: Q2 Under 10 and Q4 Just exploring',
      answers: { 1: 'Residential furniture', 2: 'Under 10', 3: 'Adding capacity', 4: 'Just exploring', 5: 'Entirely in-house', 6: 'No, I want to decide myself' },
      expectedTitle: 'A conversation first'
    },
    {
      name: 'Case 5: Normal set',
      answers: { 1: 'Residential furniture', 2: '10 to 50', 3: 'Adding capacity', 4: 'In 3 to 6 months', 5: 'Entirely in-house', 6: 'No, I want to decide myself' },
      expectedTitle: 'A good fit'
    }
  ];

  const results = [];

  for (const tc of testCases) {
    const page = await browser.newPage();
    await page.goto('http://localhost:8000/quick-fit-check.html', { waitUntil: 'networkidle0' });

    // Select each radio button by value
    for (let q = 1; q <= 6; q++) {
      const val = tc.answers[q];
      await page.evaluate((qNum, valStr) => {
        const radios = Array.from(document.querySelectorAll(`input[name="q${qNum}"]`));
        const match = radios.find(r => r.value.trim().toLowerCase() === valStr.trim().toLowerCase());
        if (match) {
          match.checked = true;
          match.dispatchEvent(new Event('change', { bubbles: true }));
        }
      }, q, val);
    }

    // Submit form
    await page.evaluate(() => {
      document.querySelector('#fit-check-form button[type="submit"]').click();
    });

    await new Promise(r => setTimeout(r, 200));

    // Inspect result elements
    const resData = await page.evaluate(() => {
      const statusEl = document.getElementById('result-status');
      const descEl = document.getElementById('result-desc');
      const ctaBtn = document.getElementById('result-cta-btn');
      return {
        title: statusEl ? statusEl.innerText.trim() : '',
        desc: descEl ? descEl.innerText.trim() : '',
        ctaText: ctaBtn ? ctaBtn.innerText.trim() : '',
        ctaHref: ctaBtn ? ctaBtn.getAttribute('href') : ''
      };
    });

    results.push({
      case: tc.name,
      expectedTitle: tc.expectedTitle,
      actualTitle: resData.title,
      ctaText: resData.ctaText,
      ctaHref: resData.ctaHref,
      descSnippet: resData.desc.slice(0, 80) + '...',
      pass: resData.title === tc.expectedTitle
    });

    await page.close();
  }

  await browser.close();
  fs.writeFileSync('qa/verification/H3_RESULTS.json', JSON.stringify(results, null, 2), 'utf8');
  console.log('H3 test suite completed:');
  console.table(results);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
