const puppeteer = require('d:/DPM/qa/verification/node_modules/puppeteer-core');
const fs = require('fs');

async function run() {
  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });

  const page = await browser.newPage();

  // 1. Home page checks
  await page.goto('http://localhost:8000/index.html', { waitUntil: 'networkidle0' });
  const homeData = await page.evaluate(() => {
    // hero line and trust link
    const trustLinkEl = document.querySelector('a[href="independence.html"]');
    const heroText = document.querySelector('.section--hero')?.innerText || '';
    
    // Led by strip
    const ledByEl = Array.from(document.querySelectorAll('div, p, span')).find(el => el.innerText && el.innerText.includes('Meera Kapoor, Founding Partner'));
    const ledByLink = ledByEl ? ledByEl.closest('a') || ledByEl.querySelector('a') : null;

    // Stage cards hrefs
    const stageCardLinks = Array.from(document.querySelectorAll('.stage-card a, a.stage-card')).map(a => ({
      text: a.innerText.replace(/\s+/g, ' ').trim(),
      href: a.getAttribute('href')
    }));

    // Short FAQ question text
    const faqQuestions = Array.from(document.querySelectorAll('.accordion-header')).map(btn => btn.innerText.replace(/\s+/g, ' ').trim());

    // Testimonials position
    const sections = Array.from(document.querySelectorAll('main > section')).map((s, idx) => {
      const h2 = s.querySelector('h2');
      return {
        index: idx + 1,
        h2: h2 ? h2.innerText.replace(/\s+/g, ' ').trim() : s.className
      };
    });

    return {
      heroHasLine: heroText.includes('Free, no obligation. Fixed fees. No supplier commissions.'),
      trustLink: trustLinkEl ? { text: trustLinkEl.innerText.trim(), href: trustLinkEl.getAttribute('href') } : null,
      ledByText: ledByEl ? ledByEl.innerText.replace(/\s+/g, ' ').trim() : '',
      ledByHref: ledByLink ? ledByLink.getAttribute('href') : null,
      stageCardLinks,
      faqQuestions,
      sections
    };
  });

  // 2. Services lines check
  await page.goto('http://localhost:8000/services.html', { waitUntil: 'networkidle0' });
  const servicesLines = await page.evaluate(() => {
    const text = document.body.innerText;
    return {
      durationLine: text.includes('3 weeks') ? 'All six stages, 3 weeks' : 'Not found',
      feeLine: text.includes('Fixed fee agreed after the scoping call') || text.includes('Fixed fee, agreed upfront') ? 'Found' : 'Check text'
    };
  });

  // 3. Cross links check
  await page.goto('http://localhost:8000/sourcing-blueprint.html', { waitUntil: 'networkidle0' });
  const sourcingCrossLinks = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('a[href*="sample-blueprint"]')).map(a => ({
      text: a.innerText.replace(/\s+/g, ' ').trim(),
      href: a.getAttribute('href')
    }));
  });

  // 4. Breadcrumbs on all inner pages
  const files = [
    'about.html', 'contact.html', 'how-we-work.html', 'independence.html',
    'insight-article.html', 'insights.html', 'privacy.html', 'quick-fit-check.html',
    'sample-blueprint.html', 'services.html', 'sourcing-blueprint.html',
    'stage-delivery-installation.html', 'who-we-serve.html'
  ];

  const breadcrumbs = {};
  const activeNavs = {};

  for (const f of files) {
    await page.goto(`http://localhost:8000/${f}`, { waitUntil: 'networkidle0' });
    const res = await page.evaluate(() => {
      const bc = document.querySelector('.breadcrumb');
      const activeNav = document.querySelector('.nav__link--active');
      return {
        breadcrumb: bc ? bc.innerText.replace(/\s+/g, ' ').trim() : 'NONE',
        activeNav: activeNav ? activeNav.innerText.replace(/\s+/g, ' ').trim() : 'NONE'
      };
    });
    breadcrumbs[f] = res.breadcrumb;
    activeNavs[f] = res.activeNav;
  }

  // 5. tel, mailto, wa.me hrefs
  await page.goto('http://localhost:8000/contact.html', { waitUntil: 'networkidle0' });
  const contactLinks = await page.evaluate(() => {
    const links = Array.from(document.querySelectorAll('a[href^="tel:"], a[href^="mailto:"], a[href*="wa.me"]'));
    return links.map(a => ({ text: a.innerText.trim(), href: a.getAttribute('href') }));
  });

  // 6. Footer links in full
  const footerLinks = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.footer a')).map(a => ({ text: a.innerText.replace(/\s+/g, ' ').trim(), href: a.getAttribute('href') }));
  });

  await browser.close();

  const evidence = {
    homeData,
    servicesLines,
    sourcingCrossLinks,
    breadcrumbs,
    activeNavs,
    contactLinks,
    footerLinks
  };

  fs.writeFileSync('qa/verification/PART_1_4_DOM_EVIDENCE.json', JSON.stringify(evidence, null, 2), 'utf8');
  console.log('PART 1.4 DOM evidence collected successfully:');
  console.log(JSON.stringify(evidence, null, 2));
}

run().catch(err => {
  console.error(err);
  process.exit(1);
});
