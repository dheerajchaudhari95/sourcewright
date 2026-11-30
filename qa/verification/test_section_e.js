const puppeteer = require('./node_modules/puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE_URL = 'http://localhost:8000';
const EVIDENCE_FILE = path.resolve(__dirname, 'evidence/section_e.txt');

(async () => {
  let logOutput = [];
  function log(str) {
    console.log(str);
    logOutput.push(str);
  }

  log('=== SECTION E: INTERACTIONS AUDIT ===\n');

  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  // E1 & E2: Navigation & active nav state
  log('E1 & E2: NAVIGATION ITEMS & ACTIVE STATE AUDIT');
  const pagesToCheck = [
    { page: 'index.html', expectedActive: '(None)' },
    { page: 'services.html', expectedActive: 'Services' },
    { page: 'how-we-work.html', expectedActive: 'How we work' },
    { page: 'sourcing-blueprint.html', expectedActive: 'Sourcing Blueprint' },
    { page: 'sample-blueprint.html', expectedActive: 'Sample Blueprint' },
    { page: 'who-we-serve.html', expectedActive: 'Who we serve' },
    { page: 'insights.html', expectedActive: 'Insights' },
    { page: 'about.html', expectedActive: 'About' },
    { page: 'independence.html', expectedActive: 'Independence' },
    { page: 'contact.html', expectedActive: '(None)' },
    { page: 'quick-fit-check.html', expectedActive: '(None)' }
  ];

  for (const item of pagesToCheck) {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/${item.page}`, { waitUntil: 'networkidle0' });
    const activeText = await p.evaluate(() => {
      const el = document.querySelector('.nav__link--active, .header__nav .active');
      return el ? el.innerText.trim() : '(None)';
    });
    const match = activeText === item.expectedActive;
    log(`  - Page: ${item.page.padEnd(25)} | Active Nav Found: ${activeText.padEnd(20)} | Expected: ${item.expectedActive.padEnd(20)} | ${match ? 'PASS' : 'FAIL'}`);
    await p.close();
  }
  log('');

  // E3: FAQ accordions
  log('E3: FAQ ACCORDIONS (Click, Keyboard Enter & Space, aria-expanded)');
  const faqPages = [
    'services.html',
    'sourcing-blueprint.html',
    'independence.html',
    'contact.html',
    'stage-delivery-installation.html'
  ];

  for (const fp of faqPages) {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/${fp}`, { waitUntil: 'networkidle0' });

    const faqStats = await p.evaluate(() => {
      const accordionHeaders = Array.from(document.querySelectorAll('.accordion-header, .faq-item__trigger'));
      const accordionItems = Array.from(document.querySelectorAll('.accordion-item, .faq-item'));
      const openItems = accordionItems.filter(i => i.classList.contains('accordion-item--open') || i.classList.contains('faq-item--open'));
      return {
        total: accordionHeaders.length,
        openByDefault: openItems.length,
        firstTriggerTag: accordionHeaders[0] ? accordionHeaders[0].tagName : 'None',
        firstTriggerClass: accordionHeaders[0] ? accordionHeaders[0].className : 'None',
        firstAriaExpanded: accordionHeaders[0] ? accordionHeaders[0].getAttribute('aria-expanded') : 'None'
      };
    });

    log(`Page ${fp}: ${faqStats.total} FAQ triggers found (${faqStats.openByDefault} open by default).`);

    if (faqStats.total > 0) {
      const trigger = await p.$('.accordion-header, .faq-item__trigger');
      if (trigger) {
        const initialExpanded = await p.evaluate(el => el.getAttribute('aria-expanded'), trigger);
        await trigger.click();
        await new Promise(r => setTimeout(r, 200));
        const afterClickExpanded = await p.evaluate(el => el.getAttribute('aria-expanded'), trigger);

        // Test Enter key
        await trigger.focus();
        await p.keyboard.press('Enter');
        await new Promise(r => setTimeout(r, 200));
        const afterEnterExpanded = await p.evaluate(el => el.getAttribute('aria-expanded'), trigger);

        // Test Space key
        await p.keyboard.press('Space');
        await new Promise(r => setTimeout(r, 200));
        const afterSpaceExpanded = await p.evaluate(el => el.getAttribute('aria-expanded'), trigger);

        const works = initialExpanded !== afterClickExpanded;
        log(`  Item 1: initial aria-expanded=${initialExpanded} -> after click=${afterClickExpanded} -> after Enter=${afterEnterExpanded} -> after Space=${afterSpaceExpanded} | Click Toggles: ${works ? 'YES' : 'NO (Unresponsive)'}`);
      }
    }
    await p.close();
  }
  log('');

  // E4: Insights filters & newsletter
  log('E4: INSIGHTS FILTER PILLS & NEWSLETTER');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/insights.html`, { waitUntil: 'networkidle0' });

    const pills = await p.$$('.filter-pill');
    log(`Filter pills found: ${pills.length}`);

    for (let i = 0; i < pills.length; i++) {
      const pill = pills[i];
      const pillText = await p.evaluate(el => el.innerText.trim(), pill);
      await pill.click();
      await new Promise(r => setTimeout(r, 200));

      const filterResult = await p.evaluate(() => {
        const cards = Array.from(document.querySelectorAll('.article-card')).filter(c => {
          return window.getComputedStyle(c).display !== 'none';
        });
        const countBadge = document.getElementById('article-count');
        return {
          visibleCards: cards.length,
          badgeText: countBadge ? countBadge.innerText.trim() : '(No badge found)'
        };
      });

      log(`  Pill "${pillText}": visible articles=${filterResult.visibleCards}, count badge text="${filterResult.badgeText}"`);
    }

    // Newsletter form test
    log('Testing newsletter email form...');
    const emailInput = await p.$('#newsletter-email, input[type="email"]');
    const submitBtn = await p.$('#newsletter-form button, .newsletter form button');

    if (emailInput && submitBtn) {
      // Invalid email
      await emailInput.type('invalid-email');
      await submitBtn.click();
      await new Promise(r => setTimeout(r, 200));
      const invalidValidation = await p.evaluate(el => el.validationMessage || el.getAttribute('aria-invalid'), emailInput);
      log(`  Newsletter invalid email message: "${invalidValidation}"`);

      // Valid email
      await emailInput.click({ clickCount: 3 });
      await p.keyboard.press('Backspace');
      await emailInput.type('founder@example.com');
      await submitBtn.click();
      await new Promise(r => setTimeout(r, 300));
      const successText = await p.evaluate(() => {
        const s = document.getElementById('newsletter-success') || document.querySelector('.newsletter__success, .alert--success');
        return s ? s.innerText.trim() : '(None)';
      });
      log(`  Newsletter valid submission result: "${successText}"`);
    }
    await p.close();
  }
  log('');

  // E5: Insight article TOC & Copy Link
  log('E5: INSIGHT ARTICLE "ON THIS PAGE" & COPY LINK');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/insight-article.html`, { waitUntil: 'networkidle0' });

    const tocLinks = await p.$$eval('.toc-link', els => els.map(e => ({
      text: e.innerText.trim(),
      href: e.getAttribute('href')
    })));
    log(`TOC links found (${tocLinks.length}): ${tocLinks.map(t => `${t.text} (${t.href})`).join(', ')}`);

    // Copy link test
    const copyBtn = await p.$('#copy-link-btn');
    if (copyBtn) {
      const initialText = await p.evaluate(el => el.innerText.trim(), copyBtn);
      await copyBtn.click();
      await new Promise(r => setTimeout(r, 200));
      const afterClickText = await p.evaluate(el => el.innerText.trim(), copyBtn);
      log(`Copy button (#copy-link-btn) text: initial="${initialText}" -> after click="${afterClickText}"`);
    } else {
      log('Copy link button (#copy-link-btn) not found');
    }
    await p.close();
  }
  log('');

  // E6 & E7: Contact form & Booking confirmation
  log('E6 & E7: CONTACT FORM SUBMISSION & BOOKING CONFIRMATION');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/contact.html`, { waitUntil: 'networkidle0' });

    log('Submitting empty contact form...');
    const submitBtn = await p.$('#contact-form button[type="submit"], #contact-form .btn--primary');
    if (submitBtn) {
      await submitBtn.click();
      await new Promise(r => setTimeout(r, 300));

      const emptyErrors = await p.$$eval('.form-field--error, .form-error', els => els.map(e => e.innerText.trim()));
      log(`Empty submission errors displayed (${emptyErrors.length} fields): ${emptyErrors.slice(0, 3).join(' | ')}`);

      // Fill invalid email
      log('Entering invalid email...');
      const emailField = await p.$('#email');
      if (emailField) {
        await emailField.type('invalid_email_test');
        await submitBtn.click();
        await new Promise(r => setTimeout(r, 300));
        const emailError = await p.evaluate(() => {
          const group = document.getElementById('group-email');
          const err = group ? group.querySelector('.form-error') : null;
          return err ? err.innerText.trim() : (group && group.classList.contains('form-field--error') ? 'Field flagged error' : '(None)');
        });
        log(`Invalid email error displayed: "${emailError}"`);
      }

      // Fill valid data
      log('Entering valid data and submitting form...');
      await p.evaluate(() => {
        const setVal = (id, val) => {
          const el = document.getElementById(id);
          if (el) { el.value = val; el.dispatchEvent(new Event('input', { bubbles: true })); }
        };
        setVal('name', 'Rohit Malhotra');
        setVal('role', 'Managing Director');
        setVal('company', 'Malhotra Home Furnishings');
        setVal('location', 'Panipat, Haryana');
        setVal('phone', '+91 98100 12345');
        setVal('employees', '50-200');
        setVal('product', 'Solid wood residential');
        setVal('decision', 'Delivery and installation outsourcing');
        setVal('email', 'rohit@malhotrafurnishings.in');
        setVal('message', 'Evaluating delivery and installation outsourcing.');
      });

      await Promise.all([
        p.waitForNavigation({ waitUntil: 'networkidle0' }).catch(() => {}),
        submitBtn.click()
      ]);

      const currentUrl = p.url();
      log(`Navigation after valid submission: ${currentUrl}`);

      const bookingData = await p.evaluate(() => {
        const bodyText = document.body.innerText;
        const refEl = document.getElementById('conf-ref');
        const bodyEl = document.getElementById('conf-body');
        return {
          h1: document.querySelector('h1') ? document.querySelector('h1').innerText.trim() : 'N/A',
          refText: refEl ? refEl.innerText.trim() : '(None)',
          bodyText: bodyEl ? bodyEl.innerText.trim() : '(None)',
          rawContainsName: bodyText.includes('Rohit') || bodyText.includes('Malhotra'),
          rawContainsEmail: bodyText.includes('rohit@malhotrafurnishings.in')
        };
      });

      log(`Booking confirmation page (after form submit):`);
      log(`  H1: "${bookingData.h1}"`);
      log(`  Reference ID shown: "${bookingData.refText}"`);
      log(`  Personalized body message: "${bookingData.bodyText}"`);
      log(`  Contains submitted name: ${bookingData.rawContainsName}`);
    }
    await p.close();

    // Direct booking confirmation check (E7)
    log('Checking booking confirmation opened directly (clean session)...');
    const pDirect = await browser.newPage();
    await pDirect.goto(`${BASE_URL}/booking-confirmation.html`, { waitUntil: 'networkidle0' });
    const directData = await pDirect.evaluate(() => {
      const refEl = document.getElementById('conf-ref');
      const bodyEl = document.getElementById('conf-body');
      const text = document.body.innerText;
      return {
        refText: refEl ? refEl.innerText.trim() : '(None)',
        bodyText: bodyEl ? bodyEl.innerText.trim() : '(None)',
        hasRohit: text.includes('Rohit'),
        hasRefDefault: text.includes('SW-2026-0142') || (refEl && refEl.innerText.includes('SW-2026-0142')),
        hasEmailDefault: text.includes('rohit@malhotrafurnishings.in')
      };
    });
    log(`Direct booking confirmation defaults:`);
    log(`  Reference ID: "${directData.refText}"`);
    log(`  Body text: "${directData.bodyText}"`);
    log(`  Shows Rohit default: ${directData.hasRohit}`);
    log(`  Shows SW-2026-0142 default: ${directData.hasRefDefault}`);
    await pDirect.close();
  }
  log('');

  // E8: Quick fit check logic
  log('E8: QUICK FIT CHECK LOGIC AUDIT');
  {
    const p = await browser.newPage();

    const runCase = async (name, answers) => {
      await p.goto(`${BASE_URL}/quick-fit-check.html`, { waitUntil: 'networkidle0' });
      await p.evaluate(ans => {
        for (const [qName, val] of Object.entries(ans)) {
          const radio = document.querySelector(`input[name="${qName}"][value="${val}"]`);
          if (radio) {
            radio.checked = true;
            radio.dispatchEvent(new Event('change', { bubbles: true }));
          }
        }
        const btn = document.querySelector('button[type="submit"], #fit-check-form button');
        if (btn) btn.click();
      }, answers);
      await new Promise(r => setTimeout(r, 200));

      const result = await p.evaluate(() => {
        const resStatus = document.getElementById('result-status');
        const resDesc = document.getElementById('result-desc');
        const stages = Array.from(document.querySelectorAll('#stages-container .stage-pill, #stages-container li')).map(s => s.innerText.trim());
        return {
          status: resStatus ? resStatus.innerText.trim() : '(None)',
          desc: resDesc ? resDesc.innerText.trim() : '(None)',
          stages: stages.join(', ') || '(None)'
        };
      });
      log(`  Case ${name}:`);
      log(`    Result Status: "${result.status}"`);
      log(`    Result Description: "${result.desc}"`);
      log(`    Stages Shown: "${result.stages}"`);
    };

    await runCase('(a) Q6 Yes (Consultant working)', { q6: 'yes' });
    await runCase('(b) Q1 Something else', { q1: 'other' });
    await runCase('(c) Q1 Office or hospitality furniture', { q1: 'office' });
    await runCase('(d) Q2 Under 10 cr with Q4 Just exploring', { q2: 'under10', q4: 'exploring' });
    await runCase('(e) Normal answer set (Residential, 10-50 cr, Capacity, Making a decision, 6 months, No)', {
      q1: 'residential', q2: '10to50', q3: 'capacity', q4: 'decision', q5: 'six_months', q6: 'no'
    });

    log('Testing five Q3 options stages mapping:');
    const q3Options = [
      { key: 'capacity', label: 'Adding capacity' },
      { key: 'cost', label: 'Reducing cost' },
      { key: 'quality', label: 'Fixing delivery or quality' },
      { key: 'region', label: 'Entering a new region' },
      { key: 'unsure', label: 'Not sure yet' }
    ];

    for (const opt of q3Options) {
      await p.evaluate(optKey => {
        const radio = document.querySelector(`input[name="q3"][value="${optKey}"]`);
        if (radio) {
          radio.checked = true;
          radio.dispatchEvent(new Event('change', { bubbles: true }));
        }
        const btn = document.querySelector('#fit-check-form button');
        if (btn) btn.click();
      }, opt.key);
      await new Promise(r => setTimeout(r, 200));
      const stages = await p.evaluate(() => {
        return Array.from(document.querySelectorAll('#stages-container .stage-pill, #stages-container li')).map(s => s.innerText.trim()).join(', ');
      });
      log(`    Q3 "${opt.label}": stages shown = [${stages}]`);
    }

    // Incomplete answers
    log('Testing submission when not all questions answered:');
    await p.goto(`${BASE_URL}/quick-fit-check.html`, { waitUntil: 'networkidle0' });
    await p.evaluate(() => {
      const radio = document.querySelector(`input[name="q1"][value="residential"]`);
      if (radio) radio.checked = true;
      const btn = document.querySelector('#fit-check-form button');
      if (btn) btn.click();
    });
    await new Promise(r => setTimeout(r, 200));
    const incompleteRes = await p.evaluate(() => {
      const resStatus = document.getElementById('result-status');
      const err = document.querySelector('.form-error, .alert');
      return {
        status: resStatus ? resStatus.innerText.trim() : '(None)',
        error: err ? err.innerText.trim() : '(None)'
      };
    });
    log(`    Incomplete answers result: Status="${incompleteRes.status}", Error="${incompleteRes.error}"`);

    await p.close();
  }
  log('');

  // E9: Diagnostic intake
  log('E9: DIAGNOSTIC INTAKE WIZARD');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/diagnostic-intake.html`, { waitUntil: 'networkidle0' });

    const step3State = await p.evaluate(() => {
      const activeNav = document.querySelector('.step-nav--active');
      const visiblePane = Array.from(document.querySelectorAll('[id^="pane-"]')).find(el => window.getComputedStyle(el).display !== 'none');
      const h1 = document.querySelector('h1') ? document.querySelector('h1').innerText.trim() : '';
      return {
        activeNavText: activeNav ? activeNav.innerText.trim().replace(/\s+/g, ' ') : '(None)',
        visiblePaneId: visiblePane ? visiblePane.id : '(None)',
        h1
      };
    });
    log(`Initial step on load: visible pane=${step3State.visiblePaneId}, active nav="${step3State.activeNavText}", H1="${step3State.h1}"`);

    // Click Back button
    const backBtn = await p.$('#wizard-back-btn');
    if (backBtn) {
      await backBtn.click();
      await new Promise(r => setTimeout(r, 200));
      const afterBack = await p.evaluate(() => {
        const visiblePane = Array.from(document.querySelectorAll('[id^="pane-"]')).find(el => window.getComputedStyle(el).display !== 'none');
        return visiblePane ? visiblePane.id : '(None)';
      });
      log(`After clicking Back: visible pane=${afterBack}`);

      // Click Continue button
      const continueBtn = await p.$('#wizard-continue-btn');
      if (continueBtn) {
        await continueBtn.click();
        await new Promise(r => setTimeout(r, 200));
        const afterContinue = await p.evaluate(() => {
          const visiblePane = Array.from(document.querySelectorAll('[id^="pane-"]')).find(el => window.getComputedStyle(el).display !== 'none');
          return visiblePane ? visiblePane.id : '(None)';
        });
        log(`After clicking Continue: visible pane=${afterContinue}`);
      }
    }

    // Skip step test
    const skipBtn = await p.$('#skip-step-btn, [data-action="skip"], button.btn--link');
    if (skipBtn) {
      await skipBtn.click();
      await new Promise(r => setTimeout(r, 200));
      const skipState = await p.evaluate(() => {
        const note = document.querySelector('.confidence-note, [id*="skip"], .alert');
        const inputs = Array.from(document.querySelectorAll('#pane-3 input, #pane-3 textarea'));
        const disabled = inputs.every(i => i.disabled);
        return {
          noteText: note ? note.innerText.trim() : '(No note)',
          fieldsDisabled: disabled
        };
      });
      log(`After clicking Skip button: note="${skipState.noteText}", fields disabled=${skipState.fieldsDisabled}`);
    }

    // Reload page to test localStorage persistence
    log('Testing reload persistence (localStorage)...');
    await p.reload({ waitUntil: 'networkidle0' });
    const afterReload = await p.evaluate(() => {
      const visiblePane = Array.from(document.querySelectorAll('[id^="pane-"]')).find(el => window.getComputedStyle(el).display !== 'none');
      return visiblePane ? visiblePane.id : '(None)';
    });
    log(`After page reload: visible pane=${afterReload}`);

    await p.close();
  }
  log('');

  // E10: Sample blueprint links
  log('E10: SAMPLE BLUEPRINT NAVIGATION LINKS');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/sample-blueprint.html`, { waitUntil: 'networkidle0' });

    const bpLinks = await p.$$eval('a[href*="delivery"]', els => els.map(e => ({
      text: e.innerText.trim(),
      href: e.getAttribute('href')
    })));
    log(`Sample Blueprint links to delivery detail (${bpLinks.length}): ${bpLinks.map(l => `"${l.text}" -> ${l.href}`).join(' | ')}`);

    // Check Previous and Next on sample-blueprint-delivery.html
    await p.goto(`${BASE_URL}/sample-blueprint-delivery.html`, { waitUntil: 'networkidle0' });
    const prevNext = await p.$$eval('.stage-nav a, a[class*="prev"], a[class*="next"]', els => els.map(e => ({
      text: e.innerText.trim(),
      href: e.getAttribute('href')
    })));
    log(`Sample Stage Detail Prev/Next links: ${prevNext.map(l => `"${l.text}" -> ${l.href}`).join(' | ')}`);

    // Back to overview link
    const backToOverview = await p.$eval('a[href="sample-blueprint.html"]', a => a.innerText.trim()).catch(() => '(None)');
    log(`Back to blueprint overview link: "${backToOverview}"`);
    await p.close();
  }
  log('');

  // E11: Hover, focus, disabled states
  log('E11: HOVER, FOCUS & DISABLED STATES AUDIT');
  {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/index.html`, { waitUntil: 'networkidle0' });

    const btnStyles = await p.evaluate(() => {
      const btn = document.querySelector('a.btn--primary, button.btn--primary');
      if (!btn) return 'None';
      const s = window.getComputedStyle(btn);
      return {
        bg: s.backgroundColor,
        color: s.color,
        radius: s.borderRadius
      };
    });
    log(`Button primary normal style: bg=${btnStyles.bg}, color=${btnStyles.color}, radius=${btnStyles.radius}`);

    // Check focus outline definition in CSS
    const focusStyle = await p.evaluate(() => {
      const btn = document.querySelector('a.btn--primary');
      if (btn) btn.focus();
      return btn ? window.getComputedStyle(btn).outline : 'None';
    });
    log(`Button focus outline computed: ${focusStyle}`);
    await p.close();
  }
  log('');

  // E12: Dead clickables
  log('E12: UNRESPONSIVE / DEAD CLICKABLES AUDIT');
  const checkPages = ['index.html', 'services.html', 'insights.html', 'sample-blueprint.html', 'stage-delivery-installation.html'];
  for (const cp of checkPages) {
    const p = await browser.newPage();
    await p.goto(`${BASE_URL}/${cp}`, { waitUntil: 'networkidle0' });

    const deadClickables = await p.evaluate(() => {
      const dead = [];
      const btns = Array.from(document.querySelectorAll('button:not([type="submit"]):not([disabled])'));
      for (const b of btns) {
        if (!b.onclick && !b.getAttribute('data-action') && !b.getAttribute('aria-controls') && !b.getAttribute('data-filter') && !b.classList.contains('faq-item__trigger') && !b.classList.contains('accordion-header') && !b.classList.contains('header__hamburger')) {
          dead.push(`button "${b.innerText.trim()}"`);
        }
      }
      const emptyLinks = Array.from(document.querySelectorAll('a[href="#"]')).map(a => `a[href="#"] "${a.innerText.trim()}"`);
      return { deadButtons: dead, hashLinks: emptyLinks };
    });

    log(`Page ${cp}: dead buttons=${deadClickables.deadButtons.length} (${deadClickables.deadButtons.join(', ') || 'None'}), empty hash links=${deadClickables.hashLinks.length}`);
    await p.close();
  }

  await browser.close();

  fs.writeFileSync(EVIDENCE_FILE, logOutput.join('\n'), 'utf-8');
  log(`\nSection E complete. Saved to ${EVIDENCE_FILE}`);
})();
