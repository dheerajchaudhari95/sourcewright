const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const AXE_SRC = fs.readFileSync('qa/verification/node_modules/axe-core/axe.min.js', 'utf8');

const ALL_PAGES = [
  'index.html', 'services.html', 'sourcing-blueprint.html', 'how-we-work.html',
  'sample-blueprint.html', 'sample-blueprint-document.html', 'independence.html',
  'contact.html', 'who-we-serve.html', 'stage-delivery-installation.html',
  'insights.html', 'insight-article.html', 'about.html', 'quick-fit-check.html',
  'diagnostic-intake.html', 'booking-confirmation.html', 'privacy.html', 'styleguide.html'
];

const INNER_PAGES = [
  'about.html', 'contact.html', 'how-we-work.html', 'independence.html',
  'insight-article.html', 'insights.html', 'privacy.html', 'quick-fit-check.html',
  'sample-blueprint.html', 'services.html', 'sourcing-blueprint.html',
  'stage-delivery-installation.html', 'who-we-serve.html'
];

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // --- PART 1.2 & 1.3 ---
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/contact.html', { waitUntil: 'load' });
  const contactPre = await page.evaluate(() => {
    const cb = document.getElementById('consent-check');
    const labelSpan = cb ? cb.closest('label').querySelector('span') : null;
    const policyLink = labelSpan ? labelSpan.querySelector('a[href="privacy.html"]') : null;
    const headerBtn = document.querySelector('.header__actions .btn');
    return {
      checkboxCheckedDefault: cb ? cb.checked : null,
      checkboxRequired: cb ? cb.required : null,
      labelText: labelSpan ? labelSpan.innerText.trim() : '',
      policyLinkHref: policyLink ? policyLink.getAttribute('href') : '',
      headerBtnCountOnContact: headerBtn ? 1 : 0
    };
  });
  await page.click('#contact-form button[type="submit"]');
  await new Promise(r => setTimeout(r, 150));
  const consentError = await page.evaluate(() => {
    const cb = document.getElementById('consent-check');
    const grp = cb ? cb.closest('.form-group') : null;
    const err = grp ? grp.querySelector('.form-error') : null;
    return err ? err.innerText.trim() : '';
  });

  await page.goto('http://localhost:8000/booking-confirmation.html', { waitUntil: 'load' });
  const headerBtnOnConfirm = await page.evaluate(() => document.querySelectorAll('.header__actions .btn').length);

  // --- PART 1.4 ---
  await page.goto('http://localhost:8000/index.html', { waitUntil: 'load' });
  const homeEvidence = await page.evaluate(() => {
    const heroSec = document.querySelector('.section--hero');
    const trustAnchor = heroSec ? heroSec.querySelector('a[href="independence.html"]') : null;
    const ledByCard = Array.from(document.querySelectorAll('div')).find(d => d.innerText && d.innerText.includes('LED BY') && d.innerText.includes('Meera Kapoor'));
    const ledByLink = ledByCard ? ledByCard.querySelector('a[href="about.html"]') : null;
    const stageLinks = Array.from(document.querySelectorAll('.stage-card')).map(a => ({
      title: a.querySelector('.stage-card__title')?.innerText.trim() || '',
      href: a.getAttribute('href')
    }));
    const faqBtns = Array.from(document.querySelectorAll('.accordion-header')).map(b => b.innerText.replace(/\s+/g, ' ').trim());
    const sections = Array.from(document.querySelectorAll('main > section')).map((s, i) => {
      const h2 = s.querySelector('h2');
      const hasQuote = !!s.querySelector('.quote-block, blockquote');
      return {
        pos: i + 1,
        label: h2 ? h2.innerText.trim() : (hasQuote ? 'Testimonials' : s.className)
      };
    });
    const heroCtaLine = Array.from(heroSec.querySelectorAll('p')).find(p => p.innerText.includes('Free, no obligation'))?.innerText.trim() || '';
    const proofText = document.querySelector('.stats-grid')?.innerText.replace(/\s+/g, ' ').trim() || '';
    const indepText = Array.from(document.querySelectorAll('main > section')).find(s => s.innerText.includes('Advice with no one'))?.innerText.replace(/\s+/g, ' ').trim() || '';

    return {
      heroCtaLine,
      trustLink: trustAnchor ? { text: trustAnchor.innerText.trim(), href: trustAnchor.getAttribute('href') } : null,
      ledByText: ledByCard ? ledByCard.innerText.replace(/\s+/g, ' ').trim() : '',
      ledByHref: ledByLink ? ledByLink.getAttribute('href') : '',
      stageLinks,
      faqBtns,
      sections,
      proofHas3Weeks: proofText.includes('3 weeks'),
      indepHasFixedFee: indepText.includes('Fixed fee, agreed upfront')
    };
  });

  await page.goto('http://localhost:8000/services.html', { waitUntil: 'load' });
  const servicesSource = await page.evaluate(() => {
    const card1 = document.querySelector('.content-card');
    const card1Meta = card1 ? card1.innerText.split('\n').find(l => l.includes('3 weeks')) || '' : '';
    const feeFaq = Array.from(document.querySelectorAll('.accordion-item')).find(i => i.innerText.includes('How is the fee set?'));
    return {
      durationSourceLine: card1Meta.trim(),
      feeSourceLine: feeFaq ? feeFaq.querySelector('.accordion-panel, .accordion-body')?.innerText.trim() || '' : ''
    };
  });

  await page.goto('http://localhost:8000/sourcing-blueprint.html', { waitUntil: 'load' });
  const sourcingCross = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('main a[href*="sample-blueprint"]')).map(a => ({
      text: a.innerText.replace(/\s+/g, ' ').trim(),
      href: a.getAttribute('href')
    }));
  });

  const breadcrumbs = {};
  const activeNavs = {};
  for (const p of INNER_PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
    const res = await page.evaluate(() => ({
      bc: document.querySelector('.breadcrumb')?.innerText.replace(/\s+/g, ' ').trim() || 'NONE',
      nav: document.querySelector('.nav__link--active')?.innerText.trim() || 'NONE'
    }));
    breadcrumbs[p] = res.bc;
    activeNavs[p] = res.nav;
  }
  await page.goto('http://localhost:8000/sample-blueprint-document.html', { waitUntil: 'load' });
  activeNavs['sample-blueprint-document.html'] = await page.evaluate(() => document.querySelector('.nav__link--active')?.innerText.trim() || 'NONE');

  await page.goto('http://localhost:8000/contact.html', { waitUntil: 'load' });
  const contactChannels = await page.evaluate(() =>
    Array.from(document.querySelectorAll('a[href^="tel:"], a[href^="mailto:"], a[href*="wa.me"]')).map(a => ({
      text: a.innerText.trim(),
      href: a.getAttribute('href')
    }))
  );
  const footerLinks = await page.evaluate(() =>
    Array.from(document.querySelectorAll('.footer a')).map(a => ({
      text: a.innerText.trim(),
      href: a.getAttribute('href')
    }))
  );

  // --- 3.1 & 3.3 DOCUMENT GEOMETRY, FOOTER, PRINT MEDIA ---
  await page.setViewport({ width: 1200, height: 1200 });
  await page.goto('http://localhost:8000/sample-blueprint-document.html', { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  const docCheck = await page.evaluate(() => {
    const pages = Array.from(document.querySelectorAll('.doc-page'));
    return pages.map((el, i) => {
      const h2 = el.querySelector('h2')?.innerText.trim() || '';
      const footer = el.querySelector('.doc-running-footer')?.innerText.replace(/\s+/g, ' ').trim() || '';
      return {
        page: i + 1,
        id: el.id,
        title: h2,
        clientW: el.clientWidth,
        scrollW: el.scrollWidth,
        clientH: el.clientHeight,
        scrollH: el.scrollHeight,
        clips: el.scrollWidth > el.clientWidth || el.scrollHeight > el.clientHeight,
        hasDisclosure: footer.includes('Sample for a fictional client, Kalyan Woodcraft Pvt. Ltd. Figures are illustrative.'),
        hasPageLabel: footer.includes(`Page ${i + 1} of 12`)
      };
    });
  });

  await page.emulateMediaType('print');
  const printDisplay = await page.evaluate(() => {
    const sel = (s) => {
      const el = document.querySelector(s);
      return el ? getComputedStyle(el).display : 'missing';
    };
    return {
      utilityBar: sel('#utility-bar-mount'),
      header: sel('#header-mount'),
      footer: sel('#footer-mount'),
      banner: sel('.doc-web-banner'),
      toolbar: sel('.doc-toolbar'),
      stickyBar: sel('.mobile-sticky-bar')
    };
  });
  await page.emulateMediaType('screen');

  // --- 3.4 GATEWAY & PREVIEWS ---
  const consoleErrors = [];
  page.on('console', msg => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto('http://localhost:8000/sample-blueprint.html', { waitUntil: 'load' });
  const gatewayData = await page.evaluate(() => {
    const iframes = Array.from(document.querySelectorAll('.doc-preview-viewport iframe')).map(f => ({
      src: f.getAttribute('src'),
      title: f.getAttribute('title'),
      ariaHidden: f.getAttribute('aria-hidden')
    }));
    const readBtn = Array.from(document.querySelectorAll('a.btn')).find(a => a.innerText.includes('Read the sample blueprint'));
    const bookBtn = Array.from(document.querySelectorAll('a.btn')).find(a => a.innerText.includes('Book a free 30-minute call'));
    return {
      iframes,
      readBtnHref: readBtn ? readBtn.getAttribute('href') : '',
      bookBtnHref: bookBtn ? bookBtn.getAttribute('href') : ''
    };
  });

  // Verify each preview iframe URL returns HTTP 200
  const iframeStatuses = [];
  for (const fr of gatewayData.iframes) {
    const resp = await page.goto(`http://localhost:8000/${fr.src}`, { waitUntil: 'load' });
    iframeStatuses.push({ src: fr.src, status: resp.status() });
  }

  // Check zero links remaining to sample-blueprint-delivery.html across all active pages
  let deliveryLinksFound = [];
  for (const p of ALL_PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
    const hits = await page.evaluate(() =>
      Array.from(document.querySelectorAll('a[href*="sample-blueprint-delivery.html"]')).map(a => a.getAttribute('href'))
    );
    if (hits.length > 0) deliveryLinksFound.push({ page: p, hits });
  }

  // --- 3.5 MOBILE REFLOW (390 & 768) ---
  const reflowResults = [];
  for (const p of ['sample-blueprint-document.html', 'sample-blueprint.html']) {
    for (const w of [390, 768]) {
      await page.setViewport({ width: w, height: 844 });
      await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
      const res = await page.evaluate(() => ({
        overflow: document.documentElement.scrollWidth > window.innerWidth,
        scrollW: document.documentElement.scrollWidth,
        winW: window.innerWidth,
        pageLabelsCount: document.querySelectorAll('.doc-running-footer').length
      }));
      reflowResults.push({ page: p, width: w, ...res });
    }
  }

  // --- 3.6 OVERFLOW & AXE ACROSS ALL 18 PAGES ---
  let overflowFailures = [];
  for (const p of ALL_PAGES) {
    for (const w of [1440, 1024, 768, 390]) {
      await page.setViewport({ width: w, height: 800 });
      await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
      const ov = await page.evaluate(() => ({
        hasOverflow: document.documentElement.scrollWidth > window.innerWidth,
        diff: document.documentElement.scrollWidth - window.innerWidth
      }));
      if (ov.hasOverflow) overflowFailures.push({ page: p, width: w, diff: ov.diff });
    }
  }

  await page.setViewport({ width: 1440, height: 900 });
  let totalAxeViolations = 0;
  const axeDetails = [];
  for (const p of ALL_PAGES) {
    await page.goto(`http://localhost:8000/${p}`, { waitUntil: 'load' });
    await page.evaluate(AXE_SRC);
    const axeRes = await page.evaluate(async () => await window.axe.run());
    if (axeRes.violations.length > 0) {
      totalAxeViolations += axeRes.violations.length;
      axeDetails.push({ page: p, violations: axeRes.violations.map(v => `${v.id} (${v.impact})`) });
    }
  }

  await browser.close();

  // --- 3.2 NO PDF / NO DOWNLOAD CHECK ---
  const pdfDownloadHits = [];
  function walkCheck(dir) {
    for (const f of fs.readdirSync(dir)) {
      if (f === 'node_modules' || f === '.git') continue;
      const p = path.join(dir, f);
      if (fs.statSync(p).isDirectory()) {
        if (f === 'downloads') pdfDownloadHits.push('DIR: ' + p);
        walkCheck(p);
      } else {
        if (f.endsWith('.pdf') || f.includes('build-pdf')) pdfDownloadHits.push('FILE: ' + p);
        if (/\.(html|js|css|md|txt)$/i.test(f) && (dir.startsWith('sourcewright-prototype') || dir.startsWith('extract'))) {
          const lines = fs.readFileSync(p, 'utf8').split('\n');
          lines.forEach((l, i) => {
            if (/\b(pdf|download)/i.test(l)) pdfDownloadHits.push(`${p}:${i + 1}: ${l.trim().slice(0, 80)}`);
          });
        }
      }
    }
  }
  walkCheck('sourcewright-prototype');
  walkCheck('extract');

  // --- EM DASH SCAN ---
  let emDashes = [];
  function scanDash(dir) {
    for (const f of fs.readdirSync(dir)) {
      if (f === 'node_modules' || f === '.git') continue;
      const p = path.join(dir, f);
      if (fs.statSync(p).isDirectory()) scanDash(p);
      else if (/\.(html|js|css|md|txt)$/i.test(f)) {
        const txt = fs.readFileSync(p, 'utf8');
        if (txt.includes('\u2014') || txt.includes('&mdash;')) emDashes.push(p);
      }
    }
  }
  scanDash('sourcewright-prototype');
  scanDash('extract');

  const canonicalOut = execSync('python audit_canonical.py', { encoding: 'utf8' });

  const report = {
    part1_2: { contactPre, consentError },
    part1_3: { contact: contactPre.headerBtnCountOnContact, confirm: headerBtnOnConfirm },
    part1_4: { homeEvidence, servicesSource, sourcingCross, breadcrumbs, activeNavs, contactChannels, footerLinks },
    part3_1: docCheck,
    part3_2: { pdfDownloadHits },
    part3_3: { pageCount: docCheck.length, printDisplay },
    part3_4: { gatewayData, iframeStatuses, consoleErrors, deliveryLinksFound },
    part3_5: reflowResults,
    part3_6: {
      overflowFailuresCount: overflowFailures.length,
      overflowFailures,
      totalAxeViolations,
      axeDetails,
      canonicalSummary: canonicalOut.split('\n').filter(l => l.includes('SUMMARY')).join(''),
      emDashesCount: emDashes.length
    }
  };

  fs.writeFileSync('qa/verification/PART3_FULL_RESULTS.json', JSON.stringify(report, null, 2), 'utf8');
  console.log('ALL PART 3 CHECKS COMPLETE');
  console.log('3.1 clips:', docCheck.filter(d => d.clips).length);
  console.log('3.2 pdfDownloadHits:', pdfDownloadHits.length);
  console.log('3.3 pages:', docCheck.length, 'disclosureMissing:', docCheck.filter(d => !d.hasDisclosure).length, 'pageLabelMissing:', docCheck.filter(d => !d.hasPageLabel).length);
  console.log('3.3 printDisplay:', printDisplay);
  console.log('3.4 deliveryLinksFound:', deliveryLinksFound.length, 'consoleErrors:', consoleErrors.length);
  console.log('3.5 reflowResults:', reflowResults);
  console.log('3.6 overflowFailures:', overflowFailures.length, 'axeViolations:', totalAxeViolations, 'emDashes:', emDashes.length);
  console.log('3.6 canonical:', report.part3_6.canonicalSummary);
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
