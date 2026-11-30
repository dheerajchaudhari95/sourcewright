const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();
  await page.goto('http://localhost:8000/contact.html', { waitUntil: 'networkidle0' });

  // 1. Check required attributes
  const fieldAttrs = await page.evaluate(() => {
    return {
      fullNameRequired: document.getElementById('full-name')?.required || false,
      companyRequired: document.getElementById('company-name')?.required || false,
      phoneRequired: document.getElementById('phone-number')?.required || false,
      emailRequired: document.getElementById('work-email')?.required || false,
      roleRequired: document.getElementById('your-role')?.required || false,
      cityRequired: document.getElementById('city-state')?.required || false,
      consentRequired: document.getElementById('consent-check')?.required || false
    };
  });

  // 2. Submit empty form
  await page.click('button[type="submit"]');
  await new Promise(r => setTimeout(r, 200));

  const emptySubmitErrors = await page.evaluate(() => {
    const errorEl = document.querySelector('.form-error-banner, #form-error');
    const fieldErrors = Array.from(document.querySelectorAll('.form-error')).map(e => e.innerText.trim());
    return {
      hasErrorBanner: !!errorEl,
      bannerText: errorEl ? errorEl.innerText.trim() : '',
      fieldErrorsCount: fieldErrors.length,
      fieldErrors
    };
  });

  // 3. Fill required fields and submit
  await page.evaluate(() => {
    document.getElementById('full-name').value = 'Rajesh Sharma';
    document.getElementById('company-name').value = 'Sharma Woodworks';
    document.getElementById('phone-number').value = '+91 98765 43210';
    document.getElementById('work-email').value = 'rajesh@sharmawood.com';
    document.getElementById('consent-check').checked = true;
  });

  // Submit and wait for navigation
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle0' }),
    page.evaluate(() => {
      document.querySelector('#contact-form button[type="submit"]').click();
    })
  ]);

  const navUrl = page.url();

  // Check booking confirmation page for intake card
  const intakeCardDetails = await page.evaluate(() => {
    const cardTitle = Array.from(document.querySelectorAll('h3, h2')).find(h => h.innerText.includes('Make the call more useful'));
    const btn = Array.from(document.querySelectorAll('a, button')).find(b => b.innerText.includes('Open the diagnostic intake'));
    return {
      hasCard: !!cardTitle,
      title: cardTitle ? cardTitle.innerText.trim() : '',
      hasBtn: !!btn,
      btnText: btn ? btn.innerText.trim() : '',
      btnHref: btn ? btn.getAttribute('href') : ''
    };
  });

  await browser.close();

  const results = {
    fieldAttrs,
    emptySubmitErrors,
    navigation: {
      destination: navUrl,
      reachedConfirmation: navUrl.includes('booking-confirmation.html')
    },
    intakeCard: intakeCardDetails
  };

  fs.writeFileSync('qa/verification/H5_RESULTS.json', JSON.stringify(results, null, 2), 'utf8');
  console.log('H5 test suite completed:');
  console.log(JSON.stringify(results, null, 2));
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
