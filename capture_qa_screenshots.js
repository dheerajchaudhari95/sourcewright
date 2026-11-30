const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

const PROTOTYPE_DIR = path.join(__dirname, 'sourcewright-prototype');
const QA_DIR = path.join(PROTOTYPE_DIR, 'qa');

if (!fs.existsSync(QA_DIR)) {
  fs.mkdirSync(QA_DIR, { recursive: true });
}

const PAGES = [
  'index.html',
  'services.html',
  'sourcing-blueprint.html',
  'how-we-work.html',
  'sample-blueprint.html',
  'sample-blueprint-delivery.html',
  'independence.html',
  'contact.html',
  'who-we-serve.html',
  'stage-delivery-installation.html',
  'insights.html',
  'insight-article.html',
  'about.html',
  'quick-fit-check.html',
  'diagnostic-intake.html',
  'booking-confirmation.html',
  'privacy.html'
];

async function captureAll() {
  console.log('Launching browser using:', CHROME_PATH);
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu']
  });

  const page = await browser.newPage();

  for (const pageName of PAGES) {
    const filePath = path.join(PROTOTYPE_DIR, pageName);
    const fileUrl = 'file:///' + filePath.replace(/\\/g, '/');
    const baseName = pageName.replace('.html', '');

    // Desktop screenshot: 1440x900
    await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
    await page.goto(fileUrl, { waitUntil: 'load', timeout: 15000 });
    const desktopOut = path.join(QA_DIR, `${baseName}-desktop-1440.png`);
    await page.screenshot({ path: desktopOut, fullPage: true });
    console.log(`Captured Desktop 1440: ${baseName}`);

    // Mobile screenshot: 390x844
    await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
    await page.goto(fileUrl, { waitUntil: 'load', timeout: 15000 });
    const mobileOut = path.join(QA_DIR, `${baseName}-mobile-390.png`);
    await page.screenshot({ path: mobileOut, fullPage: true });
    console.log(`Captured Mobile 390: ${baseName}`);
  }

  await browser.close();
  console.log('All 34 screenshots captured successfully in qa/ directory!');
}

captureAll().catch(err => {
  console.error('Screenshot error:', err);
  process.exit(1);
});
