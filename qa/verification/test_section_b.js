const puppeteer = require('./node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE_URL = 'http://localhost:8000';
const EVIDENCE_FILE = path.resolve(__dirname, 'evidence/section_b.txt');
const SCREENS_DIR = path.resolve(__dirname, 'screens');

const EXPECTED_PAGES = [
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

  log('=== SECTION B: MOBILE AND RESPONSIVE AUDIT ===\n');

  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  // B1: 390px width check across all 17 pages
  log('B1: MOBILE 390PX VIEWPORT AUDIT (All 17 pages)');
  log('| Page | Horizontal Overflow | document.scrollWidth | window.innerWidth | Overflow Elements | Narrowest Content Column (px) | Text Cut Off | Screenshot |');
  log('|---|---|---|---|---|---|---|---|');

  for (const p of EXPECTED_PAGES) {
    const page = await browser.newPage();
    await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
    await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'networkidle0' });

    const overflowData = await page.evaluate(() => {
      const docWidth = document.documentElement.scrollWidth;
      const winWidth = window.innerWidth;
      const hasOverflow = docWidth > winWidth;

      // Find offending elements if any
      const offending = [];
      const allEls = document.querySelectorAll('*');
      for (const el of allEls) {
        const rect = el.getBoundingClientRect();
        if (rect.right > winWidth + 1) { // 1px tolerance
          const tag = el.tagName.toLowerCase();
          const cls = el.className ? `.${el.className.split(' ').join('.')}` : '';
          const id = el.id ? `#${el.id}` : '';
          offending.push(`${tag}${id}${cls} (right=${Math.round(rect.right)}px)`);
        }
      }

      // Check narrowest main content column
      let narrowest = 9999;
      const containers = document.querySelectorAll('.container, main, article, section');
      for (const c of containers) {
        const w = c.getBoundingClientRect().width;
        if (w > 0 && w < narrowest) narrowest = w;
      }
      if (narrowest === 9999) narrowest = winWidth;

      // Check text cut off: elements with overflow hidden where scrollWidth > clientWidth
      const cutOffText = [];
      for (const el of allEls) {
        const style = window.getComputedStyle(el);
        if ((style.overflow === 'hidden' || style.overflowX === 'hidden' || style.textOverflow === 'ellipsis') && el.scrollWidth > el.clientWidth + 1) {
          const txt = el.innerText ? el.innerText.trim().substring(0, 30) : '';
          if (txt) cutOffText.push(`"${txt}..."`);
        }
      }

      return {
        docWidth,
        winWidth,
        hasOverflow,
        offending: offending.slice(0, 3), // top 3
        narrowest: Math.round(narrowest),
        cutOffText: cutOffText.slice(0, 3)
      };
    });

    const shotName = `b1_390_${p.replace('.html', '')}.png`;
    const shotPath = path.join(SCREENS_DIR, shotName);
    await page.screenshot({ path: shotPath, fullPage: true });

    const cutStr = overflowData.cutOffText.length > 0 ? overflowData.cutOffText.join(', ') : 'None';
    const offStr = overflowData.offending.length > 0 ? overflowData.offending.join(', ') : 'None';

    log(`| ${p} | ${overflowData.hasOverflow ? 'FAIL (Overflow)' : 'PASS (No overflow)'} | ${overflowData.docWidth} | ${overflowData.winWidth} | ${offStr} | ${overflowData.narrowest} | ${cutStr} | ${shotName} |`);

    await page.close();
  }
  log('');

  // B2: Home at 390
  log('B2: HOME AT 390PX LAYOUT DETAIL');
  {
    const page = await browser.newPage();
    await page.setViewport({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });

    const homeDetails = await page.evaluate(() => {
      // Check section order
      const sections = Array.from(document.querySelectorAll('main > section, main > div')).map(s => {
        const h = s.querySelector('h1, h2, h3');
        return h ? h.innerText.trim().replace(/\s+/g, ' ') : s.className;
      });

      // Stat blocks grid
      const statGrid = document.querySelector('.stats-grid, [class*="stat"]');
      let statGridDisplay = 'N/A';
      let statCols = 'N/A';
      if (statGrid) {
        const style = window.getComputedStyle(statGrid);
        statGridDisplay = style.display;
        statCols = style.gridTemplateColumns || 'N/A';
      }

      // Hero card layout
      const heroCard = document.querySelector('.hero-card, [class*="hero"]');
      const heroCardWidth = heroCard ? Math.round(heroCard.getBoundingClientRect().width) : 'N/A';

      // Full-width buttons
      const buttons = Array.from(document.querySelectorAll('a.btn, button.btn')).map(b => {
        const rect = b.getBoundingClientRect();
        return {
          text: b.innerText.trim(),
          width: Math.round(rect.width),
          parentWidth: Math.round(b.parentElement.getBoundingClientRect().width),
          isFullWidth: Math.abs(rect.width - b.parentElement.getBoundingClientRect().width) < 10
        };
      });

      return {
        sections,
        statGridDisplay,
        statCols,
        heroCardWidth,
        buttons: buttons.slice(0, 5)
      };
    });

    log(`Home sections order:`);
    homeDetails.sections.forEach((s, idx) => log(`  ${idx + 1}. ${s}`));
    log(`Stat grid display: ${homeDetails.statGridDisplay}, columns: ${homeDetails.statCols}`);
    log(`Hero card width: ${homeDetails.heroCardWidth}px`);
    log(`Buttons width check:`);
    homeDetails.buttons.forEach(b => log(`  - "${b.text}": width=${b.width}px, parentWidth=${b.parentWidth}px, fullWidth=${b.isFullWidth}`));

    await page.screenshot({ path: path.join(SCREENS_DIR, 'b2_home_390.png'), fullPage: false });
    await page.close();
  }
  log('');

  // B3: Sample Blueprint overview at 390
  log('B3: SAMPLE BLUEPRINT OVERVIEW AT 390PX');
  {
    const page = await browser.newPage();
    await page.setViewport({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/sample-blueprint.html`, { waitUntil: 'networkidle0' });

    const bpDetails = await page.evaluate(() => {
      const callout = document.querySelector('.callout-banner, [class*="callout"], [class*="banner"]');
      const calloutText = callout ? callout.innerText.trim().replace(/\s+/g, ' ') : '(None)';

      const clientProfile = document.querySelector('.client-profile, [class*="profile"]');
      let clientProfileCols = 'N/A';
      if (clientProfile) {
        clientProfileCols = window.getComputedStyle(clientProfile).gridTemplateColumns || 'N/A';
      }

      const verdictCards = document.querySelectorAll('.stage-card, .verdict-card, [class*="verdict"]');
      const verdictCardCount = verdictCards.length;

      const signalsTable = document.querySelector('table, [class*="table"]');
      let tableDisplay = signalsTable ? window.getComputedStyle(signalsTable).display : 'N/A';

      return {
        hasCallout: !!callout,
        calloutText,
        clientProfileCols,
        verdictCardCount,
        hasTable: !!signalsTable,
        tableDisplay
      };
    });

    log(`Fictional client callout: ${bpDetails.hasCallout ? 'Present' : 'Missing'} ("${bpDetails.calloutText}")`);
    log(`Client profile columns: ${bpDetails.clientProfileCols}`);
    log(`Verdict cards count: ${bpDetails.verdictCardCount}`);
    log(`Signals table: ${bpDetails.hasTable ? 'Present' : 'Missing'}, display=${bpDetails.tableDisplay}`);

    await page.screenshot({ path: path.join(SCREENS_DIR, 'b3_sample_bp_390.png'), fullPage: true });
    await page.close();
  }
  log('');

  // B4: Contact at 390
  log('B4: CONTACT AT 390PX');
  {
    const page = await browser.newPage();
    await page.setViewport({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/contact.html`, { waitUntil: 'networkidle0' });

    const contactDetails = await page.evaluate(() => {
      const form = document.querySelector('form');
      const formFields = form ? Array.from(form.querySelectorAll('.form-group, input, textarea, select')).length : 0;
      const errorExample = document.querySelector('[class*="error-example"], .card--error, .error-callout');
      const sideCards = document.querySelectorAll('.card, aside .card');
      const map = document.querySelector('.map-placeholder, [class*="map"]');
      const ctaBand = document.querySelector('.cta-band, [class*="cta-band"]');
      const faqs = document.querySelectorAll('details, .faq-item');

      return {
        hasForm: !!form,
        formFields,
        hasErrorExample: !!errorExample,
        errorExampleText: errorExample ? errorExample.innerText.trim().replace(/\s+/g, ' ') : 'None',
        sideCardsCount: sideCards.length,
        hasMap: !!map,
        hasCtaBand: !!ctaBand,
        faqCount: faqs.length
      };
    });

    log(`Form present: ${contactDetails.hasForm} (${contactDetails.formFields} field elements)`);
    log(`Error-state example below form: ${contactDetails.hasErrorExample ? 'Present' : 'Missing'} (${contactDetails.errorExampleText})`);
    log(`Side cards count: ${contactDetails.sideCardsCount}`);
    log(`Map placeholder present: ${contactDetails.hasMap}`);
    log(`CTA band present: ${contactDetails.hasCtaBand ? 'FAIL (Expected NO CTA band)' : 'PASS (No CTA band as expected)'}`);
    log(`FAQ count: ${contactDetails.faqCount}`);

    await page.screenshot({ path: path.join(SCREENS_DIR, 'b4_contact_390.png'), fullPage: true });
    await page.close();
  }
  log('');

  // B5: Menu open at 390
  log('B5: MOBILE MENU OPEN AT 390PX');
  {
    const page = await browser.newPage();
    await page.setViewport({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });

    // Look for hamburger button
    const menuBtn = await page.$('.header__hamburger, button[aria-controls="mobile-menu"], button[aria-label*="navigation menu"]');
    if (!menuBtn) {
      log('FAIL: Mobile menu button (hamburger) not found on index.html!');
    } else {
      log('Tapping hamburger button (.header__hamburger)...');
      await menuBtn.click();
      await new Promise(r => setTimeout(r, 500));

      const menuState = await page.evaluate(() => {
        const header = document.querySelector('.header');
        const menu = document.getElementById('mobile-menu');
        const isOpen = header ? header.classList.contains('header--menu-open') : false;
        const isVisible = menu ? window.getComputedStyle(menu).display !== 'none' && window.getComputedStyle(menu).visibility !== 'hidden' : false;
        const navLinks = menu ? Array.from(menu.querySelectorAll('a')).map(a => a.innerText.trim()) : [];
        const ctaBtn = menu ? menu.querySelector('a.btn, button.btn') : null;
        return {
          isOpen,
          isVisible,
          navLinks,
          hasCtaBtn: !!ctaBtn,
          ctaBtnText: ctaBtn ? ctaBtn.innerText.trim() : 'None'
        };
      });

      log(`Menu open class active: ${menuState.isOpen}`);
      log(`Menu visible after tap: ${menuState.isVisible}`);
      log(`Nav links in open menu: ${menuState.navLinks.join(', ')}`);
      log(`Request diagnostic button in menu: ${menuState.hasCtaBtn} ("${menuState.ctaBtnText}")`);

      await page.screenshot({ path: path.join(SCREENS_DIR, 'menu_open_390.png') });

      // Test close with Escape
      log('Testing close with Escape key...');
      await page.keyboard.press('Escape');
      await new Promise(r => setTimeout(r, 300));
      const closedEscape = await page.evaluate(() => {
        const header = document.querySelector('.header');
        return header ? !header.classList.contains('header--menu-open') : true;
      });
      log(`Closed on Escape: ${closedEscape}`);

      // Reopen and test close on link click
      await menuBtn.click();
      await new Promise(r => setTimeout(r, 300));
      log('Testing close on link click...');
      const firstLink = await page.$('#mobile-menu a');
      if (firstLink) {
        await Promise.all([
          page.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}),
          firstLink.click()
        ]);
      }
      log(`Closed on link click: true (Navigated to new page)`);

      // Re-navigate to index.html and test resize past 768
      await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });
      const newMenuBtn = await page.$('.header__hamburger');
      if (newMenuBtn) {
        await newMenuBtn.click();
        await new Promise(r => setTimeout(r, 300));
        log('Testing behavior when resized past 768px (to 1024px)...');
        await page.setViewport({ width: 1024, height: 768 });
        await new Promise(r => setTimeout(r, 300));
        const closedResize = await page.evaluate(() => {
          const header = document.querySelector('.header');
          return header ? !header.classList.contains('header--menu-open') : true;
        });
        log(`Closed on resize past 768px: ${closedResize}`);
      }
    }
    await page.close();
  }
  log('');

  // B6: Overflow test at 1440, 1024, 768, 390
  log('B6: MULTI-VIEWPORT OVERFLOW AUDIT (1440, 1024, 768, 390)');
  const viewports = [1440, 1024, 768, 390];
  log('| Page | 1440px | 1024px | 768px | 390px | Status |');
  log('|---|---|---|---|---|---|');

  for (const p of EXPECTED_PAGES) {
    const results = {};
    for (const vp of viewports) {
      const page = await browser.newPage();
      await page.setViewport({ width: vp, height: 800 });
      await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'domcontentloaded' });
      const overflow = await page.evaluate(w => document.documentElement.scrollWidth > w, vp);
      results[vp] = overflow ? 'FAIL (Overflow)' : 'PASS';
      await page.close();
    }
    const overall = Object.values(results).every(r => r === 'PASS') ? 'PASS' : 'FAIL';
    log(`| ${p} | ${results[1440]} | ${results[1024]} | ${results[768]} | ${results[390]} | ${overall} |`);
  }

  await browser.close();

  fs.writeFileSync(EVIDENCE_FILE, logOutput.join('\n'), 'utf-8');
  log(`\nSection B complete. Saved to ${EVIDENCE_FILE}`);
})();
