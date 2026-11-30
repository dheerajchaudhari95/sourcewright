/**
 * SourceWright Prototype - Shared Behavior
 * Mobile navigation, accordions, accessible focus and interaction handlers.
 */
document.addEventListener('DOMContentLoaded', () => {
  // 1. Mobile Menu Toggle
  const header = document.querySelector('.header');
  const hamburger = document.querySelector('.header__hamburger');
  const mobileMenu = document.getElementById('mobile-menu');

  if (hamburger && mobileMenu && header) {
    const toggleMenu = (open) => {
      const isOpen = open !== undefined ? open : !header.classList.contains('header--menu-open');
      header.classList.toggle('header--menu-open', isOpen);
      hamburger.setAttribute('aria-expanded', isOpen.toString());
      mobileMenu.setAttribute('aria-hidden', (!isOpen).toString());
    };

    hamburger.addEventListener('click', (e) => {
      e.stopPropagation();
      toggleMenu();
    });

    // Close on Escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && header.classList.contains('header--menu-open')) {
        toggleMenu(false);
      }
    });

    // Close on link click
    mobileMenu.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => toggleMenu(false));
    });

    // Close on resize past 768px
    window.addEventListener('resize', () => {
      if (window.innerWidth > 768 && header.classList.contains('header--menu-open')) {
        toggleMenu(false);
      }
    });
  }

  // 2. FAQ Accordions (Supporting both .accordion-header and .faq-item__trigger)
  const accordionTriggers = document.querySelectorAll('.accordion-header, .faq-item__trigger');
  accordionTriggers.forEach((trigger, idx) => {
    const item = trigger.closest('.accordion-item, .faq-item');
    if (!item) return;

    const content = item.querySelector('.accordion-content, .faq-item__content');
    if (content) {
      let contentId = content.getAttribute('id');
      if (!contentId) {
        contentId = 'faq-panel-' + (idx + 1);
        content.setAttribute('id', contentId);
      }
      trigger.setAttribute('aria-controls', contentId);

      // Check current default open state
      const isOpen = item.classList.contains('accordion-item--open') || item.classList.contains('faq-item--open');
      trigger.setAttribute('aria-expanded', isOpen.toString());
      if (isOpen) {
        content.removeAttribute('hidden');
        content.style.display = 'block';
      } else {
        content.setAttribute('hidden', '');
        content.style.display = 'none';
      }
    }

    const toggleAccordion = (e) => {
      if (e) e.preventDefault();
      const isOpen = item.classList.contains('accordion-item--open') || item.classList.contains('faq-item--open');
      const nextOpen = !isOpen;

      item.classList.toggle('accordion-item--open', nextOpen);
      item.classList.toggle('faq-item--open', nextOpen);
      trigger.setAttribute('aria-expanded', nextOpen.toString());

      const icon = item.querySelector('.accordion-icon');
      if (icon) {
        icon.textContent = nextOpen ? '−' : '+';
      }

      if (content) {
        if (nextOpen) {
          content.removeAttribute('hidden');
          content.style.display = 'block';
        } else {
          content.setAttribute('hidden', '');
          content.style.display = 'none';
        }
      }
    };

    trigger.addEventListener('click', toggleAccordion);
    trigger.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ' || e.code === 'Space') {
        toggleAccordion(e);
      }
    });
  });

  // 3. In-page smooth scroll for local hash anchors
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      const targetId = this.getAttribute('href').substring(1);
      if (!targetId) return;
      const targetElement = document.getElementById(targetId);
      if (targetElement) {
        e.preventDefault();
        targetElement.scrollIntoView({ behavior: 'smooth', block: 'start' });
        targetElement.focus({ preventScroll: true });
      }
    });
  });

  // Scale embedded A4 document preview iframes to fit their viewport containers
  function scaleDocPreviews() {
    document.querySelectorAll('.doc-preview-viewport').forEach((vp) => {
      const w = vp.clientWidth;
      if (w > 0) {
        vp.style.setProperty('--preview-scale', (w / 794).toFixed(4));
      }
    });
  }
  scaleDocPreviews();
  window.addEventListener('resize', scaleDocPreviews);
});
