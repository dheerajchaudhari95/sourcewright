const puppeteer = require('./node_modules/puppeteer-core');
const axeSource = require('./node_modules/axe-core').source;
const http = require('http');
const fs = require('fs');
const path = require('path');

const PROTOTYPE_DIR = path.resolve(__dirname, '../../sourcewright-prototype');
const EVIDENCE_DIR = path.resolve(__dirname, 'evidence');
const SCREENS_DIR = path.resolve(__dirname, 'screens');

if (!fs.existsSync(EVIDENCE_DIR)) fs.mkdirSync(EVIDENCE_DIR, { recursive: true });
if (!fs.existsSync(SCREENS_DIR)) fs.mkdirSync(SCREENS_DIR, { recursive: true });

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml'
};

const ALL_PAGES = [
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
  'privacy.html',
  'styleguide.html'
];

const sleep = ms => new Promise(r => setTimeout(r, ms));

(async () => {
  console.log('=== STARTING RE-VERIFICATION SUITE ===');

  // Start internal static server
  const server = http.createServer((req, res) => {
    let reqPath = decodeURI(req.url.split('?')[0].split('#')[0]);
    if (reqPath === '/' || reqPath === '') reqPath = '/index.html';
    const filePath = path.join(PROTOTYPE_DIR, reqPath);
    if (fs.existsSync(filePath) && fs.statSync(filePath).isFile()) {
      const ext = path.extname(filePath).toLowerCase();
      res.writeHead(200, { 'Content-Type': MIME_TYPES[ext] || 'application/octet-stream' });
      fs.createReadStream(filePath).pipe(res);
    } else {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('Not Found');
    }
  });

  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const port = server.address().port;
  const BASE_URL = `http://127.0.0.1:${port}`;
  console.log(`Internal HTTP server running on ${BASE_URL}`);

  const uniqueProfileDir = path.join(require('os').tmpdir(), 'pup_prof_' + Date.now() + '_' + Math.random().toString(36).substring(2));
  fs.mkdirSync(uniqueProfileDir, { recursive: true });

  let browser;
  try {
    browser = await puppeteer.launch({
      executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
      headless: 'new',
      userDataDir: uniqueProfileDir,
      args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-gpu', '--disable-dev-shm-usage']
    });

  const page = await browser.newPage();

  // -------------------------------------------------------------
  // 6.1 Accordions on all FAQ pages
  // -------------------------------------------------------------
  console.log('\n--- 6.1 FAQ Accordions Test ---');
  let faqEvidence = '=== 6.1 FAQ ACCORDIONS VERIFICATION ===\n\n';
  const faqPages = ['services.html', 'sourcing-blueprint.html', 'independence.html', 'contact.html', 'stage-delivery-installation.html'];

  for (const fp of faqPages) {
    faqEvidence += `Testing page: ${fp}\n`;
    await page.goto(`${BASE_URL}/${fp}`, { waitUntil: 'domcontentloaded' });
    await sleep(400);

    const headers = await page.$$('.accordion-header');
    faqEvidence += `  Found ${headers.length} accordion headers\n`;

    if (headers.length > 0) {
      // Test item 1 (default open)
      const beforeExpanded1 = await page.evaluate(el => el.getAttribute('aria-expanded'), headers[0]);
      await headers[0].click();
      const afterExpanded1 = await page.evaluate(el => el.getAttribute('aria-expanded'), headers[0]);
      faqEvidence += `  Header 0: Click toggle -> before: ${beforeExpanded1}, after: ${afterExpanded1}\n`;

      if (headers.length > 1) {
        // Test item 2 (keyboard Enter toggle)
        const beforeExpanded2 = await page.evaluate(el => el.getAttribute('aria-expanded'), headers[1]);
        await headers[1].focus();
        await page.keyboard.press('Enter');
        const afterEnter2 = await page.evaluate(el => el.getAttribute('aria-expanded'), headers[1]);
        // Keyboard Space toggle
        await page.keyboard.press('Space');
        const afterSpace2 = await page.evaluate(el => el.getAttribute('aria-expanded'), headers[1]);
        faqEvidence += `  Header 1: Enter -> before: ${beforeExpanded2}, after Enter: ${afterEnter2}, after Space: ${afterSpace2}\n`;

        // Check panel hidden and focusable
        const panelHidden = await page.evaluate(el => {
          const controlsId = el.getAttribute('aria-controls');
          const panel = document.getElementById(controlsId);
          if (!panel) return 'no-panel';
          const isHidden = panel.hasAttribute('hidden') || window.getComputedStyle(panel).display === 'none';
          const focusable = panel.querySelectorAll('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])');
          return { isHidden, focusableCount: focusable.length };
        }, headers[1]);
        faqEvidence += `  Header 1 panel status: hidden=${panelHidden.isHidden}, focusableChildren=${panelHidden.focusableCount}\n`;
      }
    }
  }
  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_1_accordions.txt'), faqEvidence);

  // -------------------------------------------------------------
  // 6.2 Insights Filter Pills & Newsletter Form
  // -------------------------------------------------------------
  console.log('\n--- 6.2 Insights Filter Pills & Newsletter Test ---');
  let insightsEvidence = '=== 6.2 INSIGHTS FILTER PILLS & NEWSLETTER VERIFICATION ===\n\n';
  await page.goto(`${BASE_URL}/insights.html`, { waitUntil: 'domcontentloaded' });
  await sleep(400);

  const pills = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.pill, .filter-pill')).map(p => ({
      text: p.textContent.trim(),
      filter: p.getAttribute('data-filter')
    }));
  });
  insightsEvidence += `Pills found: ${JSON.stringify(pills)}\n`;

  const countLabelInitial = await page.evaluate(() => document.getElementById('article-count-label') ? document.getElementById('article-count-label').textContent.trim() : 'none');
  insightsEvidence += `Initial count label: ${countLabelInitial}\n`;

  // Click Delivery pill
  await page.evaluate(() => {
    const pill = Array.from(document.querySelectorAll('.pill, .filter-pill')).find(p => p.textContent.trim().toLowerCase().includes('delivery'));
    if (pill) pill.click();
  });
  await sleep(300);
  const countAfterDelivery = await page.evaluate(() => document.getElementById('article-count-label').textContent.trim());
  const visibleCardsDelivery = await page.evaluate(() => Array.from(document.querySelectorAll('.article-card')).filter(c => c.style.display !== 'none').length);
  insightsEvidence += `After Delivery pill: countLabel=${countAfterDelivery}, visibleCards=${visibleCardsDelivery}\n`;

  // Click All pill
  await page.evaluate(() => {
    const pill = Array.from(document.querySelectorAll('.pill, .filter-pill')).find(p => p.textContent.trim().toLowerCase().includes('all'));
    if (pill) pill.click();
  });
  await sleep(300);
  const countAfterAll = await page.evaluate(() => document.getElementById('article-count-label').textContent.trim());
  const visibleCardsAll = await page.evaluate(() => Array.from(document.querySelectorAll('.article-card')).filter(c => c.style.display !== 'none').length);
  insightsEvidence += `After All pill: countLabel=${countAfterAll}, visibleCards=${visibleCardsAll}\n`;

  // Newsletter invalid input
  await page.evaluate(() => {
    const input = document.getElementById('newsletter-email');
    if (input) input.value = 'invalidemail';
    const form = document.getElementById('newsletter-form');
    if (form) form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  await sleep(300);
  const invalidMsg = await page.evaluate(() => {
    const err = document.querySelector('#newsletter-form .form-error');
    return err ? err.textContent.trim() : 'none';
  });
  insightsEvidence += `Newsletter invalid input message: "${invalidMsg}"\n`;

  // Newsletter valid input
  await page.evaluate(() => {
    const input = document.getElementById('newsletter-email');
    if (input) input.value = 'test@example.com';
    const form = document.getElementById('newsletter-form');
    if (form) form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  await sleep(300);
  const validMsg = await page.evaluate(() => {
    const success = document.querySelector('#newsletter-form .form-success');
    return success ? success.textContent.trim() : 'none';
  });
  insightsEvidence += `Newsletter valid input message: "${validMsg}"\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_2_insights.txt'), insightsEvidence);

  // -------------------------------------------------------------
  // 6.3 Quick Fit Check Cases
  // -------------------------------------------------------------
  console.log('\n--- 6.3 Quick Fit Check Test ---');
  let qfcEvidence = '=== 6.3 QUICK FIT CHECK VERIFICATION ===\n\n';
  await page.goto(`${BASE_URL}/quick-fit-check.html`, { waitUntil: 'domcontentloaded' });
  await sleep(400);

  async function testQfcCase(q1, q2, q3, q4, q5, q6) {
    return await page.evaluate((q1, q2, q3, q4, q5, q6) => {
      const setRadio = (name, val) => {
        if (!val) {
          const checked = document.querySelector(`input[name="${name}"]:checked`);
          if (checked) checked.checked = false;
          return;
        }
        const r = document.querySelector(`input[name="${name}"][value="${val}"]`);
        if (r) r.checked = true;
      };
      setRadio('q1', q1);
      setRadio('q2', q2);
      setRadio('q3', q3);
      setRadio('q4', q4);
      setRadio('q5', q5);
      setRadio('q6', q6);

      const form = document.getElementById('fit-check-form');
      form.dispatchEvent(new Event('submit', { cancelable: true }));

      const status = document.getElementById('result-status').textContent.trim();
      const desc = document.getElementById('result-desc').textContent.trim();
      const btn = document.getElementById('result-cta-btn');
      const btnText = btn ? btn.textContent.trim() : '';
      const btnHref = btn ? btn.getAttribute('href') : '';
      const stages = Array.from(document.querySelectorAll('#stages-container > div > div:first-child')).map(d => d.textContent.trim());
      const errorBanner = document.querySelector('.form-error-banner');

      return { status, desc, btnText, btnHref, stages, error: errorBanner ? errorBanner.textContent.trim() : null };
    }, q1, q2, q3, q4, q5, q6);
  }

  // Case a: Canonical residential
  const caseA = await testQfcCase('Residential furniture', '10 to 30', 'Reducing cost', 'In 3 to 12 months', 'Rough figures', 'No, I want to decide myself');
  qfcEvidence += `Case A (Canonical Residential):\n  status: ${caseA.status}\n  btn: ${caseA.btnText} -> ${caseA.btnHref}\n  stages: ${caseA.stages.join(', ')}\n\n`;

  // Case b: Something else
  const caseB = await testQfcCase('Something else', '10 to 30', 'Reducing cost', 'In 3 to 12 months', 'Rough figures', 'No, I want to decide myself');
  qfcEvidence += `Case B (Something else):\n  status: ${caseB.status}\n  btn: ${caseB.btnText} -> ${caseB.btnHref}\n\n`;

  // Case c: Office or hospitality
  const caseC = await testQfcCase('Office or hospitality furniture', '10 to 30', 'Reducing cost', 'In 3 to 12 months', 'Rough figures', 'No, I want to decide myself');
  qfcEvidence += `Case C (Office or hospitality):\n  status: ${caseC.status}\n  btn: ${caseC.btnText} -> ${caseC.btnHref}\n\n`;

  // Case d: Under 10 + Just exploring
  const caseD = await testQfcCase('Residential furniture', 'Under 10', 'Reducing cost', 'Just exploring', 'Rough figures', 'No, I want to decide myself');
  qfcEvidence += `Case D (Under 10 + Just exploring):\n  status: ${caseD.status}\n  btn: ${caseD.btnText} -> ${caseD.btnHref}\n\n`;

  // Case e: Q6 Yes
  const caseE = await testQfcCase('Residential furniture', '10 to 30', 'Reducing cost', 'In 3 to 12 months', 'Rough figures', 'Yes');
  qfcEvidence += `Case E (Q6 Yes):\n  status: ${caseE.status}\n  btn: ${caseE.btnText} -> ${caseE.btnHref}\n\n`;

  // Test all Q3 triples
  const q3Options = ['Adding capacity', 'Reducing cost', 'Fixing delivery or quality', 'Entering a new region', 'Not sure yet'];
  for (const q3Opt of q3Options) {
    const res = await testQfcCase('Residential furniture', '10 to 30', q3Opt, 'In 3 to 12 months', 'Rough figures', 'No, I want to decide myself');
    qfcEvidence += `Q3 Option "${q3Opt}": stages -> [${res.stages.join(', ')}]\n`;
  }

  // Unanswered case
  const unanswered = await testQfcCase(null, '10 to 30', 'Reducing cost', 'In 3 to 12 months', 'Rough figures', 'No, I want to decide myself');
  qfcEvidence += `\nUnanswered Case: error banner -> "${unanswered.error}"\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_3_quick_fit.txt'), qfcEvidence);

  // -------------------------------------------------------------
  // 6.4 BFS Link Crawl & Stubs Audit
  // -------------------------------------------------------------
  console.log('\n--- 6.4 BFS Link Crawl Test ---');
  let crawlEvidence = '=== 6.4 BFS STATIC HREF LINK CRAWL VERIFICATION ===\n\n';
  const queue = [{ page: 'index.html', distance: 0 }];
  const visited = new Map([['index.html', 0]]);
  const hashStubs = [];

  while (queue.length > 0) {
    const { page: currPage, distance } = queue.shift();
    await page.goto(`${BASE_URL}/${currPage}`, { waitUntil: 'domcontentloaded' });

    const links = await page.evaluate(() => {
      return Array.from(document.querySelectorAll('a[href]')).map(a => ({
        href: a.getAttribute('href'),
        text: a.textContent.trim(),
        ariaDisabled: a.getAttribute('aria-disabled'),
        title: a.getAttribute('title')
      }));
    });

    for (const l of links) {
      if (l.href === '#' || l.href.startsWith('#')) {
        if (l.href === '#') {
          hashStubs.push({ page: currPage, text: l.text, disabled: l.ariaDisabled, title: l.title });
        }
        continue;
      }
      let target = l.href.split('#')[0].split('?')[0];
      if (target.endsWith('.html') && ALL_PAGES.includes(target)) {
        if (!visited.has(target)) {
          visited.set(target, distance + 1);
          queue.push({ page: target, distance: distance + 1 });
        }
      }
    }
  }

  crawlEvidence += `BFS Distances from index.html (Total reachable: ${visited.size}/${ALL_PAGES.length}):\n`;
  for (const p of ALL_PAGES) {
    const d = visited.has(p) ? visited.get(p) : 'UNREACHABLE';
    crawlEvidence += `  ${p.padEnd(35)}: Distance = ${d}\n`;
  }

  crawlEvidence += `\nRemaining href="#" stubs (Total: ${hashStubs.length}):\n`;
  for (const s of hashStubs) {
    crawlEvidence += `  Page: ${s.page.padEnd(25)} | Text: "${s.text}" | Disabled: ${s.disabled} | Title: ${s.title}\n`;
  }

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_4_crawl.txt'), crawlEvidence);

  // -------------------------------------------------------------
  // 6.5 Intake Wizard Multi-Step, Skip & Persistence
  // -------------------------------------------------------------
  console.log('\n--- 6.5 Intake Wizard Test ---');
  let intakeEvidence = '=== 6.5 INTAKE WIZARD VERIFICATION ===\n\n';
  await page.goto(`${BASE_URL}/diagnostic-intake.html`, { waitUntil: 'domcontentloaded' });
  await sleep(400);

  // Check initial active step
  const initialStep = await page.evaluate(() => {
    const p3 = document.getElementById('pane-3');
    return p3 && p3.style.display !== 'none' ? 3 : 'other';
  });
  intakeEvidence += `Initial active step: ${initialStep}\n`;

  // Test Skip step 3
  await page.evaluate(() => {
    const skip = document.getElementById('skip-step');
    if (skip) {
      skip.checked = true;
      skip.dispatchEvent(new Event('change'));
    }
  });
  await sleep(200);
  const skipStatus = await page.evaluate(() => {
    const p3 = document.getElementById('pane-3');
    const disabledInputs = Array.from(p3.querySelectorAll('input:not(#skip-step), select')).map(el => el.disabled);
    return { allDisabled: disabledInputs.every(Boolean), count: disabledInputs.length };
  });
  intakeEvidence += `Skip step 3 checked -> all ${skipStatus.count} fields disabled: ${skipStatus.allDisabled}\n`;

  // Enter test data in Step 1
  await page.evaluate(() => {
    const nav1 = document.getElementById('step-nav-1');
    if (nav1) nav1.click();
    const bName = document.getElementById('p1-business-name');
    if (bName) {
      bName.value = 'Himalayan Teak Crafts';
      bName.dispatchEvent(new Event('input'));
    }
  });
  await sleep(300);

  // Reload page and check persistence
  await page.reload({ waitUntil: 'domcontentloaded' });
  await sleep(400);
  const reloadedData = await page.evaluate(() => {
    const bName = document.getElementById('p1-business-name');
    const skip = document.getElementById('skip-step');
    return { bNameVal: bName ? bName.value : null, skipChecked: skip ? skip.checked : null };
  });
  intakeEvidence += `Reload persistence check: businessName="${reloadedData.bNameVal}", skipChecked=${reloadedData.skipChecked}\n`;

  // Step 6 submit redirect
  await page.evaluate(() => {
    const nav6 = document.getElementById('step-nav-6');
    if (nav6) nav6.click();
    const contBtn = document.getElementById('wizard-continue-btn');
    if (contBtn) contBtn.click();
  });
  await sleep(500);
  const currentUrl = page.url();
  intakeEvidence += `Step 6 continue click redirect URL: ${currentUrl}\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_5_intake.txt'), intakeEvidence);

  // -------------------------------------------------------------
  // 6.6 Contact Form & Confirmation Personalization
  // -------------------------------------------------------------
  console.log('\n--- 6.6 Contact Form & Confirmation Test ---');
  let contactEvidence = '=== 6.6 CONTACT FORM & CONFIRMATION VERIFICATION ===\n\n';
  await page.goto(`${BASE_URL}/contact.html`, { waitUntil: 'domcontentloaded' });
  await sleep(400);

  // Empty submit
  await page.evaluate(() => {
    const form = document.getElementById('contact-form') || document.getElementById('scoping-form');
    form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  await sleep(300);
  const emptyErrors = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.form-error')).map(e => e.textContent.trim());
  });
  contactEvidence += `Empty submit error count: ${emptyErrors.length}, sample message: "${emptyErrors[0]}"\n`;

  // Invalid email submit
  await page.evaluate(() => {
    const email = document.getElementById('work-email');
    if (email) {
      email.value = 'notanemail';
      email.dispatchEvent(new Event('input'));
    }
    const form = document.getElementById('contact-form') || document.getElementById('scoping-form');
    form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  await sleep(300);
  const invalidEmailMsg = await page.evaluate(() => {
    const group = document.getElementById('work-email').closest('.form-group');
    const err = group ? group.querySelector('.form-error') : null;
    return err ? err.textContent.trim() : 'none';
  });
  contactEvidence += `Invalid email error message: "${invalidEmailMsg}"\n`;

  // Valid submit
  await page.evaluate(() => {
    document.getElementById('full-name').value = 'Vikram Singhania';
    document.getElementById('company-name').value = 'Singhania Bespoke';
    document.getElementById('city-state').value = 'Jaipur, Rajasthan';
    document.getElementById('phone-number').value = '+91 98200 11223';
    document.getElementById('work-email').value = 'vikram@singhaniabespoke.in';
    document.getElementById('decision-facing').value = 'Evaluating whether to outsource assembly for our luxury line.';
    const consent = document.getElementById('consent-check');
    if (consent) consent.checked = true;

    const form = document.getElementById('contact-form') || document.getElementById('scoping-form');
    form.dispatchEvent(new Event('submit', { cancelable: true }));
  });
  await sleep(500);
  const confUrl = page.url();
  const personalizedName = await page.evaluate(() => document.getElementById('conf-body') ? document.getElementById('conf-body').textContent.trim() : 'none');
  const personalizedEmail = await page.evaluate(() => document.getElementById('conf-email') ? document.getElementById('conf-email').textContent.trim() : 'none');
  contactEvidence += `Valid submit redirected to: ${confUrl}\n`;
  contactEvidence += `Personalized body: "${personalizedName}"\n`;
  contactEvidence += `Personalized email: "${personalizedEmail}"\n`;

  // Check default fallback when opened without session
  await page.goto(`${BASE_URL}/booking-confirmation.html`, { waitUntil: 'domcontentloaded' });
  await page.evaluate(() => sessionStorage.clear());
  await page.reload({ waitUntil: 'domcontentloaded' });
  const defaultBody = await page.evaluate(() => document.getElementById('conf-body').textContent.trim());
  contactEvidence += `Direct booking-confirmation default body: "${defaultBody}"\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_6_contact.txt'), contactEvidence);

  // -------------------------------------------------------------
  // 6.7 Computed Styles & Self-Hosted Font Check
  // -------------------------------------------------------------
  console.log('\n--- 6.7 Computed Styles & Font Check ---');
  let stylesEvidence = '=== 6.7 COMPUTED STYLES & LOCAL FONTS VERIFICATION ===\n\n';

  // Desktop 1440
  await page.setViewport({ width: 1440, height: 900 });
  await page.goto(`${BASE_URL}/index.html`, { waitUntil: 'domcontentloaded' });
  await sleep(400);

  const desktopStyles = await page.evaluate(() => {
    const getStyles = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const cs = window.getComputedStyle(el);
      return {
        fontSize: cs.fontSize,
        lineHeight: cs.lineHeight,
        fontFamily: cs.fontFamily,
        fontWeight: cs.fontWeight
      };
    };

    const section = document.querySelector('.section');
    const secPadding = section ? window.getComputedStyle(section).paddingTop : 'none';

    return {
      display: getStyles('.display-title'),
      h1: getStyles('h1'),
      h2: getStyles('h2'),
      h3: getStyles('h3'),
      body: getStyles('p.body-text, p'),
      eyebrow: getStyles('.eyebrow'),
      secPadding,
      fontInter: document.fonts.check('16px Inter'),
      fontSerif: document.fonts.check('16px "Source Serif 4"')
    };
  });
  stylesEvidence += `Desktop (1440px) Typography:\n${JSON.stringify(desktopStyles, null, 2)}\n\n`;

  // Mobile 390
  await page.setViewport({ width: 390, height: 844 });
  await page.reload({ waitUntil: 'domcontentloaded' });
  await sleep(400);

  const mobileStyles = await page.evaluate(() => {
    const getStyles = (sel) => {
      const el = document.querySelector(sel);
      if (!el) return null;
      const cs = window.getComputedStyle(el);
      return {
        fontSize: cs.fontSize,
        lineHeight: cs.lineHeight
      };
    };
    const section = document.querySelector('.section');
    const secPadding = section ? window.getComputedStyle(section).paddingTop : 'none';
    return {
      display: getStyles('.display-title'),
      h1: getStyles('h1'),
      h2: getStyles('h2'),
      h3: getStyles('h3'),
      secPadding
    };
  });
  stylesEvidence += `Mobile (390px) Typography:\n${JSON.stringify(mobileStyles, null, 2)}\n\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_7_styles.txt'), stylesEvidence);

  // -------------------------------------------------------------
  // 6.8 Axe-core Accessibility Audit Across All 18 Pages
  // -------------------------------------------------------------
  console.log('\n--- 6.8 Axe-core Audit ---');
  let axeEvidence = '=== 6.8 AXE-CORE ACCESSIBILITY VERIFICATION (ALL 18 PAGES) ===\n\n';
  await page.setViewport({ width: 1440, height: 900 });

  let totalViolationsAll = 0;
  let targetViolationsCount = { 'color-contrast': 0, 'heading-order': 0, 'select-name': 0, 'label': 0 };

  for (const p of ALL_PAGES) {
    await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'domcontentloaded' });
    await page.evaluate(axeSource);
    const results = await page.evaluate(() => {
      return axe.run({
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'best-practice']
        }
      });
    });

    const vCount = results.violations.length;
    totalViolationsAll += vCount;
    axeEvidence += `Page: ${p.padEnd(35)} | Violations: ${vCount}\n`;

    for (const v of results.violations) {
      if (targetViolationsCount[v.id] !== undefined) {
        targetViolationsCount[v.id] += v.nodes.length;
      }
      axeEvidence += `  [${v.impact.toUpperCase()}] ${v.id}: ${v.description} (Nodes: ${v.nodes.length})\n`;
    }
  }

  axeEvidence += `\nTarget Zero Check:\n`;
  axeEvidence += `  color-contrast: ${targetViolationsCount['color-contrast']}\n`;
  axeEvidence += `  heading-order:  ${targetViolationsCount['heading-order']}\n`;
  axeEvidence += `  select-name:    ${targetViolationsCount['select-name']}\n`;
  axeEvidence += `  label:          ${targetViolationsCount['label']}\n`;

  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_8_axe.txt'), axeEvidence);

  // -------------------------------------------------------------
  // 6.9 Multi-Viewport Overflow Check Across All 18 Pages
  // -------------------------------------------------------------
  console.log('\n--- 6.9 Multi-Viewport Overflow Test ---');
  let overflowEvidence = '=== 6.9 MULTI-VIEWPORT OVERFLOW VERIFICATION (1440, 1024, 768, 390) ===\n\n';
  const viewports = [1440, 1024, 768, 390];
  let overflowFailures = 0;

  for (const vp of viewports) {
    await page.setViewport({ width: vp, height: 800 });
    overflowEvidence += `Viewport width: ${vp}px\n`;
    for (const p of ALL_PAGES) {
      await page.goto(`${BASE_URL}/${p}`, { waitUntil: 'domcontentloaded' });
      const overflow = await page.evaluate((width) => {
        const scrollWidth = document.documentElement.scrollWidth;
        const innerWidth = window.innerWidth;
        return {
          hasOverflow: scrollWidth > innerWidth,
          scrollWidth,
          innerWidth
        };
      }, vp);

      if (overflow.hasOverflow) {
        overflowFailures++;
        overflowEvidence += `  FAIL: ${p.padEnd(35)} scrollWidth=${overflow.scrollWidth} > innerWidth=${overflow.innerWidth}\n`;
      } else {
        overflowEvidence += `  PASS: ${p.padEnd(35)} scrollWidth=${overflow.scrollWidth} <= innerWidth=${overflow.innerWidth}\n`;
      }
    }
    overflowEvidence += '\n';
  }
  overflowEvidence += `Total Overflow Failures: ${overflowFailures}\n`;
  fs.writeFileSync(path.join(EVIDENCE_DIR, 'reverify_6_9_overflow.txt'), overflowEvidence);

  // -------------------------------------------------------------
  // 6.12 Save Screenshots at 1440 and 390
  // -------------------------------------------------------------
  console.log('\n--- 6.12 Screenshots ---');
  const screenshotPages = [
    'index.html',
    'services.html',
    'sample-blueprint.html',
    'insights.html',
    'insight-article.html',
    'quick-fit-check.html',
    'contact.html',
    'styleguide.html'
  ];

  for (const sp of screenshotPages) {
    const base = sp.replace('.html', '');
    // 1440
    await page.setViewport({ width: 1440, height: 900 });
    await page.goto(`${BASE_URL}/${sp}`, { waitUntil: 'domcontentloaded' });
    await page.screenshot({ path: path.join(SCREENS_DIR, `reverify_1440_${base}.png`), fullPage: false });

    // 390
    await page.setViewport({ width: 390, height: 844 });
    await page.goto(`${BASE_URL}/${sp}`, { waitUntil: 'domcontentloaded' });
    await page.screenshot({ path: path.join(SCREENS_DIR, `reverify_390_${base}.png`), fullPage: false });
  }

  } finally {
    if (browser) await browser.close();
    server.close();
    try {
      fs.rmSync(uniqueProfileDir, { recursive: true, force: true });
    } catch(e) {}
  }
  console.log('=== RE-VERIFICATION SUITE COMPLETED SUCCESSFULLY ===');
})();
