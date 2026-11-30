const puppeteer = require('./node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE_URL = 'http://localhost:8000';
const PROTOTYPE_DIR = path.resolve(__dirname, '../../sourcewright-prototype');
const EVIDENCE_FILE = path.resolve(__dirname, 'evidence/section_d.txt');

const EXPECTED_TOKENS = {
  '--color-ink-900': '#14201C',
  '--color-forest-700': '#12372F',
  '--color-forest-50': '#E9F0ED',
  '--color-teak-600': '#A65A22',
  '--color-teak-50': '#F7EBDD',
  '--color-slate-700': '#2F4A6B',
  '--color-slate-50': '#E8EDF3',
  '--color-canvas': '#F7F4EE',
  '--color-white': '#FFFFFF',
  '--color-stone-600': '#5B6460',
  '--color-stone-300': '#D9D4C9',
  '--color-alert-600': '#A33A2A',
  '--color-focus': '#1F6FEB'
};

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

(async () => {
  let logOutput = [];
  function log(str) {
    console.log(str);
    logOutput.push(str);
  }

  log('=== SECTION D: DESIGN SYSTEM FIDELITY AUDIT ===\n');

  // D1: Tokens
  log('D1: DESIGN TOKENS AUDIT (tokens.css vs Canonical Specifications)');
  const tokensCssPath = path.join(PROTOTYPE_DIR, 'css/tokens.css');
  let tokensContent = '';
  if (fs.existsSync(tokensCssPath)) {
    tokensContent = fs.readFileSync(tokensCssPath, 'utf-8');
  }

  log('| Token Name | Expected Value | Actual Value in tokens.css | Match Status |');
  log('|---|---|---|---|');

  for (const [token, expected] of Object.entries(EXPECTED_TOKENS)) {
    // Regex find token
    const re = new RegExp(`${token}\\s*:\\s*([^;]+);`, 'i');
    const m = tokensContent.match(re);
    const actual = m ? m[1].trim() : '(Missing)';
    const match = actual.toUpperCase() === expected.toUpperCase();
    log(`| ${token} | ${expected} | ${actual} | ${match ? 'PASS' : 'FAIL'} |`);
  }
  log('');

  // D2: Hardcoded colors
  log('D2: HARDCODED COLORS AUDIT (CSS files & Inline Styles)');
  const cssDir = path.join(PROTOTYPE_DIR, 'css');
  const cssFiles = fs.readdirSync(cssDir).filter(f => f.endsWith('.css'));
  const hexRe = /#(?:[0-9a-fA-F]{3,4}){1,2}\b/g;
  const rgbRe = /rgba?\([^)]+\)/g;

  const tokenValues = new Set(Object.values(EXPECTED_TOKENS).map(v => v.toUpperCase()));

  for (const cf of cssFiles) {
    const cp = path.join(cssDir, cf);
    const content = fs.readFileSync(cp, 'utf-8');
    // If tokens.css, hardcoded colors define tokens so skip
    if (cf === 'tokens.css') continue;
    const hexes = content.match(hexRe) || [];
    const rgbs = content.match(rgbRe) || [];
    const hardcoded = [...hexes, ...rgbs];
    log(`In css/${cf}: ${hardcoded.length} raw color values found: ${hardcoded.slice(0, 10).join(', ')}${hardcoded.length > 10 ? '...' : ''}`);
  }
  log('');

  // D3: Fonts loading and fallbacks
  log('D3: FONTS AUDIT');
  const indexHtml = fs.readFileSync(path.join(PROTOTYPE_DIR, 'index.html'), 'utf-8');
  const fontLinks = indexHtml.match(/<link[^>]+fonts[^>]+>/g) || [];
  log(`Google Fonts links in index.html: ${fontLinks.length > 0 ? fontLinks.join('\n') : 'None (No external Google Fonts link)'}`);
  
  // Check font-family in tokens.css or base.css
  const baseCss = fs.existsSync(path.join(cssDir, 'base.css')) ? fs.readFileSync(path.join(cssDir, 'base.css'), 'utf-8') : '';
  log(`Font family definitions in CSS:`);
  for (const line of (tokensContent + '\n' + baseCss).split('\n')) {
    if (line.includes('font-family')) {
      log(`  ${line.trim()}`);
    }
  }
  log('');

  // D4: Computed Type Scale on Home at 1440 and 390
  log('D4: TYPE SCALE & SPACING (Home page computed styles at 1440px and 390px)');
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  for (const vp of [1440, 390]) {
    await page.setViewport({ width: vp, height: 900 });
    await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });

    const styles = await page.evaluate(() => {
      function getComputed(sel) {
        const el = document.querySelector(sel);
        if (!el) return null;
        const s = window.getComputedStyle(el);
        return {
          fontSize: s.fontSize,
          lineHeight: s.lineHeight,
          fontFamily: s.fontFamily,
          textTransform: s.textTransform
        };
      }
      return {
        display: getComputed('.hero__title, .display, .hero h1'),
        h1: getComputed('h1'),
        h2: getComputed('h2'),
        h3: getComputed('h3'),
        body: getComputed('p.body, p'),
        eyebrow: getComputed('.eyebrow, [class*="eyebrow"]')
      };
    });

    log(`--- Viewport: ${vp}px ---`);
    log(`  Display:   ${styles.display ? `${styles.display.fontSize} / ${styles.display.lineHeight}` : 'N/A'}`);
    log(`  H1:        ${styles.h1 ? `${styles.h1.fontSize} / ${styles.h1.lineHeight}` : 'N/A'}`);
    log(`  H2:        ${styles.h2 ? `${styles.h2.fontSize} / ${styles.h2.lineHeight}` : 'N/A'}`);
    log(`  H3:        ${styles.h3 ? `${styles.h3.fontSize} / ${styles.h3.lineHeight}` : 'N/A'}`);
    log(`  Body:      ${styles.body ? `${styles.body.fontSize} / ${styles.body.lineHeight}` : 'N/A'}`);
    log(`  Eyebrow:   ${styles.eyebrow ? `${styles.eyebrow.fontSize} / ${styles.eyebrow.lineHeight} (${styles.eyebrow.textTransform})` : 'N/A'}`);
  }
  log('');

  // D5: Grid Container & Section Padding
  log('D5: GRID & CONTAINER AUDIT');
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });
  const grid1440 = await page.evaluate(() => {
    const c = document.querySelector('.container');
    const s = document.querySelector('section');
    return {
      containerMaxWidth: c ? window.getComputedStyle(c).maxWidth : 'N/A',
      containerWidth: c ? Math.round(c.getBoundingClientRect().width) : 'N/A',
      sectionPaddingTop: s ? window.getComputedStyle(s).paddingTop : 'N/A',
      sectionPaddingBottom: s ? window.getComputedStyle(s).paddingBottom : 'N/A'
    };
  });
  log(`At 1440px: Container max-width: ${grid1440.containerMaxWidth}, actual width: ${grid1440.containerWidth}px. Section padding: top=${grid1440.sectionPaddingTop}, bottom=${grid1440.sectionPaddingBottom}`);

  await page.setViewport({ width: 390, height: 844 });
  const grid390 = await page.evaluate(() => {
    const s = document.querySelector('section');
    return {
      sectionPaddingTop: s ? window.getComputedStyle(s).paddingTop : 'N/A',
      sectionPaddingBottom: s ? window.getComputedStyle(s).paddingBottom : 'N/A'
    };
  });
  log(`At 390px: Section padding: top=${grid390.sectionPaddingTop}, bottom=${grid390.sectionPaddingBottom}\n`);

  await browser.close();

  // D6: Design System Board
  log('D6: DESIGN SYSTEM BOARD CHECK');
  const possibleBoards = ['styleguide.html', 'design-system.html', 'components.html', 'tokens.html'];
  const foundBoards = possibleBoards.filter(b => fs.existsSync(path.join(PROTOTYPE_DIR, b)));
  log(`Dedicated design system board page: ${foundBoards.length > 0 ? foundBoards.join(', ') : 'MISSING (No dedicated board file found in prototype root)'}\n`);

  // D7: Inline styles count
  log('D7: INLINE STYLES AUDIT');
  log('| Page | Inline Style Count | Examples |');
  log('|---|---|---|');
  let totalInline = 0;
  for (const p of PAGES) {
    const html = fs.readFileSync(path.join(PROTOTYPE_DIR, p), 'utf-8');
    const styleMatches = html.match(/style="[^"]*"/g) || [];
    totalInline += styleMatches.length;
    const examples = styleMatches.slice(0, 2).map(s => s.replace(/"/g, "'")).join('; ');
    log(`| ${p} | ${styleMatches.length} | ${examples || 'None'} |`);
  }
  log(`Total inline styles across prototype: ${totalInline}`);

  fs.writeFileSync(EVIDENCE_FILE, logOutput.join('\n'), 'utf-8');
  log(`\nSection D complete. Saved to ${EVIDENCE_FILE}`);
})();
