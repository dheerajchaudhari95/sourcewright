/**
 * SourceWright Prototype - Shared Layout Injector
 * Injects consistent Utility Bar, Header, and Footer across all pages.
 */
(function() {
  const currentPath = window.location.pathname.split('/').pop() || 'index.html';

  const utilityBarMount = document.getElementById('utility-bar-mount');
  if (utilityBarMount) {
    utilityBarMount.setAttribute('role', 'region');
    utilityBarMount.setAttribute('aria-label', 'Contact and Advisory Notice');
    utilityBarMount.innerHTML = `
      <div class="utility-bar">
        <div class="container">
          <span class="utility-bar__tagline">Free 30-minute first call. Independent sourcing advisory for residential furniture makers</span>
          <div class="utility-bar__links">
            <a href="tel:+919810000000" class="utility-bar__link">+91 98100 00000</a>
            <a href="https://wa.me/919810000000" class="utility-bar__link" target="_blank" rel="noopener">WhatsApp</a>
            <a href="mailto:hello@sourcewright.in" class="utility-bar__link">hello@sourcewright.in</a>
          </div>
        </div>
      </div>
    `;
  }

  const headerMount = document.getElementById('header-mount');
  if (headerMount) {
    headerMount.className = 'header';
    headerMount.setAttribute('role', 'banner');
    headerMount.innerHTML = `
      <div class="container">
        <div class="header__inner">
          <a href="index.html" class="header__logo">Sourcewright</a>
          <nav class="header__nav" aria-label="Main Navigation">
            <ul class="nav__list">
              <li><a href="who-we-serve.html" class="nav__link ${currentPath === 'who-we-serve.html' ? 'nav__link--active' : ''}">Who we serve</a></li>
              <li><a href="services.html" class="nav__link ${currentPath === 'services.html' ? 'nav__link--active' : ''}">Services</a></li>
              <li><a href="sourcing-blueprint.html" class="nav__link ${currentPath === 'sourcing-blueprint.html' ? 'nav__link--active' : ''}">Sourcing Blueprint</a></li>
              <li><a href="sample-blueprint.html" class="nav__link ${currentPath === 'sample-blueprint.html' || currentPath === 'sample-blueprint-document.html' ? 'nav__link--active' : ''}">Sample Blueprint</a></li>
              <li><a href="how-we-work.html" class="nav__link ${currentPath === 'how-we-work.html' ? 'nav__link--active' : ''}">How we work</a></li>
              <li><a href="insights.html" class="nav__link ${currentPath === 'insights.html' || currentPath === 'insight-article.html' ? 'nav__link--active' : ''}">Insights</a></li>
              <li><a href="about.html" class="nav__link ${currentPath === 'about.html' ? 'nav__link--active' : ''}">About</a></li>
            </ul>
          </nav>
          <div class="header__actions">
            ${currentPath === 'contact.html' || currentPath === 'booking-confirmation.html' ? '' : '<a href="contact.html" class="btn btn--primary">Book a free call</a>'}
            <button class="header__hamburger" aria-expanded="false" aria-controls="mobile-menu" aria-label="Toggle navigation menu">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <line x1="3" y1="12" x2="21" y2="12"></line>
                <line x1="3" y1="6" x2="21" y2="6"></line>
                <line x1="3" y1="18" x2="21" y2="18"></line>
              </svg>
            </button>
          </div>
        </div>
      </div>
      <div id="mobile-menu" class="mobile-menu" aria-hidden="true">
        <ul class="mobile-menu__list">
          <li><a href="who-we-serve.html" class="mobile-menu__link ${currentPath === 'who-we-serve.html' ? 'mobile-menu__link--active' : ''}">Who we serve</a></li>
          <li><a href="services.html" class="mobile-menu__link ${currentPath === 'services.html' ? 'mobile-menu__link--active' : ''}">Services</a></li>
          <li><a href="sourcing-blueprint.html" class="mobile-menu__link ${currentPath === 'sourcing-blueprint.html' ? 'mobile-menu__link--active' : ''}">Sourcing Blueprint</a></li>
          <li><a href="sample-blueprint.html" class="mobile-menu__link ${currentPath === 'sample-blueprint.html' ? 'mobile-menu__link--active' : ''}">Sample Blueprint</a></li>
          <li><a href="how-we-work.html" class="mobile-menu__link ${currentPath === 'how-we-work.html' ? 'mobile-menu__link--active' : ''}">How we work</a></li>
          <li><a href="insights.html" class="mobile-menu__link ${currentPath === 'insights.html' ? 'mobile-menu__link--active' : ''}">Insights</a></li>
          <li><a href="about.html" class="mobile-menu__link ${currentPath === 'about.html' ? 'mobile-menu__link--active' : ''}">About</a></li>
          <li style="border-top: 1px solid var(--color-stone-300); margin: var(--space-8) 0;"></li>
          <li><a href="contact.html" class="mobile-menu__link ${currentPath === 'contact.html' ? 'mobile-menu__link--active' : ''}">Contact</a></li>
          <li><a href="quick-fit-check.html" class="mobile-menu__link ${currentPath === 'quick-fit-check.html' ? 'mobile-menu__link--active' : ''}">Quick Fit Check</a></li>
          <li><a href="independence.html" class="mobile-menu__link ${currentPath === 'independence.html' ? 'mobile-menu__link--active' : ''}">Independence</a></li>
        </ul>
        <a href="contact.html" class="btn btn--primary btn--full" style="display: block; text-align: center; margin-top: var(--space-16);">Book a free call</a>
      </div>
    `;
  }

  const footerMount = document.getElementById('footer-mount');
  if (footerMount) {
    footerMount.className = 'footer';
    footerMount.setAttribute('role', 'contentinfo');
    footerMount.innerHTML = `
      <div class="container">
        <div class="footer__grid">
          <div class="footer__brand">
            <a href="index.html" class="footer__logo">Sourcewright</a>
            <p class="footer__tagline">Independent sourcing advice for furniture makers. Make in-house. Buy from partners. Build a considered hybrid.</p>
            <p class="footer__footnote">Concept project for an academic assignment. Firm, people, clients and figures are fictional.</p>
          </div>
          <div class="footer__col">
            <div class="footer__heading" role="heading" aria-level="3">Services</div>
            <ul class="footer__list">
              <li><a href="services.html" class="footer__link">Sourcing Diagnostic</a></li>
              <li><a href="services.html#deep-dive" class="footer__link">Stage Deep-Dive</a></li>
              <li><a href="services.html#annual-review" class="footer__link">Annual Review</a></li>
              <li><a href="sourcing-blueprint.html" class="footer__link">Sourcing Blueprint</a></li>
            </ul>
          </div>
          <div class="footer__col">
            <div class="footer__heading" role="heading" aria-level="3">Resources</div>
            <ul class="footer__list">
              <li><a href="sample-blueprint.html" class="footer__link">Sample Blueprint</a></li>
              <li><a href="quick-fit-check.html" class="footer__link">Quick Fit Check</a></li>
              <li><a href="insights.html" class="footer__link">Insights Hub</a></li>
              <li><a href="independence.html" class="footer__link">Our Independence</a></li>
              <li><a href="contact.html" class="footer__link">Contact</a></li>
            </ul>
          </div>
          <div class="footer__col">
            <div class="footer__heading" role="heading" aria-level="3">Office &amp; Contact</div>
            <address class="footer__address">
              Sourcewright Advisory Pvt. Ltd.<br>
              Hindon Business Centre<br>
              Ghaziabad, Uttar Pradesh 201002<br><br>
              Phone: <a href="tel:+919810000000" class="footer__link">+91 98100 00000</a><br>
              Email: <a href="mailto:hello@sourcewright.in" class="footer__link">hello@sourcewright.in</a>
            </address>
          </div>
        </div>
        <div class="footer__bottom">
          <p>&copy; 2026 Sourcewright Advisory Pvt. Ltd. All rights reserved.</p>
          <div class="footer__bottom-links">
            <a href="privacy.html" class="footer__link">Privacy policy</a>
          </div>
        </div>
      </div>
    `;
  }

  // Mobile sticky bottom bar (Section G)
  const excludedPages = ['contact.html', 'booking-confirmation.html', 'diagnostic-intake.html'];
  const isExcluded = excludedPages.some(page => currentPath.endsWith(page));
  if (!isExcluded) {
    document.body.classList.add('has-sticky-bar');
    const stickyBar = document.createElement('div');
    stickyBar.className = 'mobile-sticky-bar';
    stickyBar.setAttribute('role', 'region');
    stickyBar.setAttribute('aria-label', 'Quick contact');
    stickyBar.innerHTML = `
      <a href="tel:+919810000000" class="bar-btn-call">Call</a>
      <a href="contact.html" class="bar-btn-cta">Book a free call</a>
    `;
    document.body.appendChild(stickyBar);
  }
})();
