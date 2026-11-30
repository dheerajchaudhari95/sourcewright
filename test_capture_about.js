const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME_PATH = fs.existsSync('C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe')
  ? 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
  : 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';

const PROTOTYPE_DIR = path.join(__dirname, 'sourcewright-prototype');
const QA_DIR = path.join(PROTOTYPE_DIR, 'qa');

async function testAboutMobile() {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu']
  });

  const page = await browser.newPage();
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
  const fileUrl = 'file:///' + path.join(PROTOTYPE_DIR, 'about.html').replace(/\\/g, '/');
  await page.goto(fileUrl, { waitUntil: 'load', timeout: 10000 });
  await page.screenshot({ path: path.join(QA_DIR, 'about-mobile-390.png'), fullPage: true });
  await browser.close();
  console.log('Recaptured about-mobile-390.png');
}

testAboutMobile().catch(console.error);
